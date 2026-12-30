# Lcom/broadcom/bt/service/btcmservice/J;->d(Ljava/lang/String;[B)Z (from ecokmc_usa_v014_250818)
# The package only takes the log line per byte ("Valid byte: ") out of it, which this build doesn't have.
.method public d(Ljava/lang/String;[B)Z
    .registers 6
    const/4 v1, 0x1
    const/4 v0, 0x0
    invoke-static {}, Lcom/android/bluetooth/a;->i()Z
    move-result v2
    if-nez v2, :cond_9
    :goto_8
    return v0
    :cond_9
    if-nez p1, :cond_13
    const-string v1, "HfDeviceBTCMSppApi"
    const-string v2, "No address"
    invoke-static {v1, v2}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I
    goto :goto_8
    :cond_13
    iget-object v2, p0, Lcom/broadcom/bt/service/btcmservice/J;->ld:Lcom/broadcom/bt/service/btcmservice/p;
    if-eqz v2, :cond_2a
    iget-object v2, p0, Lcom/broadcom/bt/service/btcmservice/J;->ld:Lcom/broadcom/bt/service/btcmservice/p;
    invoke-virtual {v2}, Lcom/broadcom/bt/service/btcmservice/p;->bM()Ljava/lang/String;
    move-result-object v2
    invoke-virtual {p1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v2
    if-eqz v2, :cond_2a
    iget-object v0, p0, Lcom/broadcom/bt/service/btcmservice/J;->ld:Lcom/broadcom/bt/service/btcmservice/p;
    invoke-virtual {v0, p1, p2}, Lcom/broadcom/bt/service/btcmservice/p;->b(Ljava/lang/String;[B)V
    move v0, v1
    goto :goto_8
    :cond_2a
    iget-object v2, p0, Lcom/broadcom/bt/service/btcmservice/J;->le:Lcom/broadcom/bt/service/btcmservice/p;
    if-eqz v2, :cond_41
    iget-object v2, p0, Lcom/broadcom/bt/service/btcmservice/J;->le:Lcom/broadcom/bt/service/btcmservice/p;
    invoke-virtual {v2}, Lcom/broadcom/bt/service/btcmservice/p;->bM()Ljava/lang/String;
    move-result-object v2
    invoke-virtual {p1, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v2
    if-eqz v2, :cond_41
    iget-object v0, p0, Lcom/broadcom/bt/service/btcmservice/J;->le:Lcom/broadcom/bt/service/btcmservice/p;
    invoke-virtual {v0, p1, p2}, Lcom/broadcom/bt/service/btcmservice/p;->b(Ljava/lang/String;[B)V
    move v0, v1
    goto :goto_8
    :cond_41
    const-string v1, "HfDeviceBTCMSppApi"
    const-string v2, "no connected socket"
    invoke-static {v1, v2}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I
    goto :goto_8
.end method
