    # Upstream Review: microsoft/garnet

    ## Why this source matters

    Garnet is a remote cache-store from Microsoft Research that offers strong performance (throughput and latency), scalability, storage, recovery, cluster sharding, key migration, and replication features. Garnet can work with existing Redis clients.

    ## Open issues sampled

    - #1696: [NullReferenceException during Auto Checkpoint when AOF is Disabled with AOF Size Limit Configured](https://github.com/microsoft/garnet/issues/1696)
- #1668: [Support `info keyspace` command](https://github.com/microsoft/garnet/issues/1668)
- #1626: [Feature Request: Support CLIENT REPLY OFF/ON/SKIP subcommands](https://github.com/microsoft/garnet/issues/1626)

    ## Open pull requests sampled

    - #1726: [Sketch out quantization tasks and calls into DiskANN](https://github.com/microsoft/garnet/pull/1726)
- #1725: [Eliminate synthetic RMW for RI.SET/RI.DEL AOF logging](https://github.com/microsoft/garnet/pull/1725)
- #1723: [[dev] Wait for Vector Set replay in tests](https://github.com/microsoft/garnet/pull/1723)

    ## Derivative angle

    Feature Cache Operations Hub exists to close the productization gap around this upstream by centering a real user, a concrete workflow, and a deployable application surface.
