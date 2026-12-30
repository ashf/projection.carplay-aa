"""reconnect_test.py: when CarPlay's reconnect waits start (carplay-aa#43) and when they must not (hmg_nemesis#384).

python3 -I native/tests/reconnect_test.py    runs the methods as they are in files/porter/delta, on a PC
"""
import os
import re

DELTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../files/porter/delta")
BT = "Lcom/broadcom/bt/service/btcmservice/"
W, SVC = BT + "Wlcp;", BT + "HfDeviceBTCMService;"
B, U = "Lcom/daudio/app/dipo/e/b;", "Lcom/daudio/app/dipo/e/u;"


def methods(name, cls):
    """{signature: [instruction or label]} of the class's added methods, or of a class the pack adds."""
    out, cur, sig = {}, None, None
    for line in open(os.path.join(DELTA, name), encoding="utf-8"):
        line = line.strip()
        if re.match(r"[CN] L", line):
            cur = line.split()[1]
        elif cur == cls and line.startswith(".method"):
            sig = line.split()[-1]
            out[sig] = []
        elif line == ".end method":
            sig = None
        elif sig and line and not line.startswith(("#", ".line", ".catch", ".registers")):
            out[sig].append(line)
    return out


class Obj(dict):
    __bool__ = lambda self: True


class VM:
    """Runs the few instructions these methods use; a call to anything not loaded is recorded and answered from `ret`."""

    def __init__(self, code, ret):
        self.code, self.ret, self.static, self.calls = code, ret, Obj(), []

    def call(self, ref, args):
        cls, sig = ref.split("->")
        self.calls.append((sig.split("(")[0], args))
        if ref in self.ret:
            r = self.ret[ref]
            return r(*args) if callable(r) else r
        if sig not in self.code.get(cls, {}):
            return None
        body = self.code[cls][sig]
        r, pc, last = {"p%d" % i: a for i, a in enumerate(args)}, 0, None
        while True:
            op, _, rest = body[pc].partition(" ")
            a = [x.strip() for x in rest.split(",")]
            pc += 1
            if op.startswith(":") or op.startswith("monitor-"):
                continue
            if op.startswith("return"):
                return r[a[0]] if a[0] else None
            jump = None
            if op.startswith("invoke-"):
                regs, target = re.match(r"\{(.*?)\}, (\S+)", rest).groups()
                last = self.call(target, [r[x.strip()] for x in regs.split(",") if x.strip()])
            elif op.startswith("move-result"):
                r[a[0]] = last
            elif op == "const-string":
                r[a[0]] = rest.split(",", 1)[1].strip()[1:-1]
            elif op.startswith("const"):
                r[a[0]] = int(a[1], 16)
            elif op.startswith("new-instance"):
                r[a[0]] = Obj()
            elif op == "add-int/lit8":
                r[a[0]] = r[a[1]] + int(a[2], 16)
            elif op == "rem-int/lit8":
                r[a[0]] = r[a[1]] % int(a[2], 16)
            elif op.startswith("sget"):
                r[a[0]] = self.static.get(a[1], 0)
            elif op.startswith("sput"):
                self.static[a[1]] = r[a[0]]
            elif op.startswith("iget"):
                r[a[0]] = r[a[1]].get(a[2].split("->")[1], 0)
            elif op.startswith("iput"):
                r[a[1]][a[2].split("->")[1]] = r[a[0]]
            elif op.startswith("goto"):
                jump = a[0]
            elif op.startswith("if-"):
                x = r[a[0]]
                if op.endswith("z"):
                    hit = {"eq": not x, "ne": bool(x), "le": isinstance(x, int) and x <= 0}[op[3:5]]
                else:
                    y = r[a[1]]
                    hit = {"eq": x == y, "ne": x != y, "le": x <= y, "ge": x >= y}[op[3:5]]
                jump = a[-1] if hit else None
            else:
                raise AssertionError("not handled: " + body[pc - 1])
            if jump:
                pc = body.index(jump)

    def count(self, name):
        return sum(c[0] == name for c in self.calls)


def dipo(live):
    vm = VM({B: methods("HKMC_DiPO.delta", B), U: methods("HKMC_DiPO.delta", U)}, {B + "->nemNowPlaying()V": None})
    b = Obj({"ah:" + U: Obj({"mSess:Z": int(live)}), "nemSess:Z": int(live), "nemWait:Z": 0, "nemGen:I": 4})
    vm.call(B + "->nemWatch()V", [b])
    assert b["nemGen:I"] == 5, "an older wait must not outlive the new link"
    return b, vm


# the phone's Bluetooth comes back while CarPlay runs: nothing waits, nothing restarts, Now Playing starts on the new link
b, vm = dipo(True)
assert b["nemSess:Z"] and not b["nemWait:Z"] and not vm.count("post") and vm.count("nemNowPlaying") == 1, "live session"
# no session: as before
b, vm = dipo(False)
assert not b["nemSess:Z"] and b["nemWait:Z"] and vm.count("post") == 2, "new session"


def car(cp="AA", phones=0, session=0, **fields):
    """Bluetooth's side with its main-thread queue: [(delay in ms, runnable)]."""
    q, svc, w = [], Obj(), Obj(fields)
    handler = "Landroid/os/Handler;->"
    if w.get("mTickPosted:Z"):
        w["mWatch:Landroid/os/Handler;"] = Obj()
        q.append((180000, w))
    vm = VM({W: methods("Bluetooth.delta", W)}, {
        W + "->inst()" + W: w,
        W + "->dark()Z": 0,
        W + "->reoffer()V": None,
        W + "->regEnd()V": None,
        W + "->applyClear()V": None,
        SVC + "->nemJ()" + BT + "J;": Obj(),
        BT + "J;->nemSvc(" + BT + "J;)" + SVC: svc,
        SVC + "->dK()Z": session,
        SVC + "->btcmGetCountConnectedDevices()I": phones,
        SVC + "->btcmIsBusy()Z": 0,
        SVC + "->h(ILandroid/bluetooth/BluetoothDevice;)Z": 1,
        "Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;": Obj(),
        "Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;": cp,
        handler + "postDelayed(Ljava/lang/Runnable;J)Z": lambda h, r, ms, *_: q.append((ms, r)) or 1,
        handler + "removeCallbacks(Ljava/lang/Runnable;)V": lambda h, r: q.clear(),
    })
    vm.static[W + "->sCarOff:Z"] = vm.static[W + "->sHold:Z"] = 1
    return vm, w, q


def tick(vm, w, q):
    vm.calls.clear()
    q.pop()
    vm.call(W + "->run()V", [w])


# Bluetooth had started with the car off, so nothing was armed: ACC ON arms it and the first tick connects
vm, w, q = car()
vm.call(W + "->onAccOn()V", [])
assert [ms for ms, _ in q] == [15000] and w["mArmed:Z"] and not vm.static[W + "->sHold:Z"], "ACC ON must arm the reconnect"
tick(vm, w, q)
assert vm.count("h") == 1 and [ms for ms, _ in q] == [15000], "first try"

# kept from the last drive at its slowest pace: the 3 min tick is replaced, not added to
vm, w, q = car(**{"mArmed:Z": 1, "mReconnects:I": 50, "mTickPosted:Z": 1})
vm.call(W + "->onAccOn()V", [])
assert [ms for ms, _ in q] == [15000] and w["mReconnects:I"] == 0, "ACC ON must restart the pace"

# never had a CarPlay phone: stays off
vm, w, q = car(cp=None)
vm.call(W + "->onAccOn()V", [])
assert not q and not w.get("mArmed:Z"), "no CarPlay phone"

# a phone is connected without CarPlay: the link watch runs again; with a session up, or no phone, it does not
for phones, session, kicks in ((1, 0, 1), (1, 1, 0), (0, 0, 0)):
    vm, w, q = car(phones=phones, session=session)
    vm.call(W + "->onAccOn()V", [])
    tick(vm, w, q)
    assert vm.count("kick") == kicks and vm.count("h") == (not phones and not session), (phones, session)
print("reconnect_test: ok")
