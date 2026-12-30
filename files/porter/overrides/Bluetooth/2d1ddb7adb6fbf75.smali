# Lcom/broadcom/bt/service/btcmservice/p;->b(Ljava/lang/String;[B)V (from ecokmc_usa_v014_250818)
# The package only takes the log line per byte ("Valid byte: ") out of it, which this build doesn't have.
.method public b(Ljava/lang/String;[B)V
    .registers 8
    iget-object v1, p0, Lcom/broadcom/bt/service/btcmservice/p;->lock:Ljava/lang/Object;
    monitor-enter v1
    :try_start_3
    iget-object v0, p0, Lcom/broadcom/bt/service/btcmservice/p;->cv:Ljava/lang/String;
    if-eqz v0, :cond_14
    iget-object v0, p0, Lcom/broadcom/bt/service/btcmservice/p;->cv:Ljava/lang/String;
    invoke-virtual {v0, p1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    :try_end_c
    .catchall {:try_start_3 .. :try_end_c} :catchall_30
    move-result v0
    if-eqz v0, :cond_14
    :try_start_f
    iget-object v0, p0, Lcom/broadcom/bt/service/btcmservice/p;->cu:Ljava/io/OutputStream;
    invoke-virtual {v0, p2}, Ljava/io/OutputStream;->write([B)V
    :try_end_14
    .catch Ljava/io/IOException; {:try_start_f .. :try_end_14} :catch_16
    .catchall {:try_start_f .. :try_end_14} :catchall_30
    :cond_14
    :goto_14
    :try_start_14
    monitor-exit v1
    return-void
    :catch_16
    move-exception v0
    const-string v2, "HfDeviceBTCMSppApi"
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "Exception during write "
    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {v3, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/Object;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    invoke-static {v2, v0}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I
    goto :goto_14
    :catchall_30
    move-exception v0
    monitor-exit v1
    :try_end_32
    .catchall {:try_start_14 .. :try_end_32} :catchall_30
    throw v0
.end method
