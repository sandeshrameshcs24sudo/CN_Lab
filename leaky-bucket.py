def leaky_bucket(cap, process, packets):
    count = 0

    print(f"Bucket Size: {cap}")
    print(f"Processing Rate: {process}")
    print(f"Incoming Packets: {packets}")
    print()
    print(f"{'Second':<10}{'Received':<18}{'Sent':<15}{'Left':<12}{'Dropped'}")
    print("-" * 65)

    for second, packet in enumerate(packets, start=1):
        count += packet
        drop = 0

        if count > cap:
            drop = count - cap
            count = cap

        sent = min(count, process)
        count -= sent

        print(f"{second:<10}{packet:<18}{sent:<15}{count:<12}{drop}")

    second = len(packets) + 1

    while count > 0:
        sent = min(count, process)
        count -= sent

        print(f"{second:<10}{0:<18}{sent:<15}{count:<12}{0}")
        second += 1

    print("\nSimulation completed.\n")


# TEST CASE 1: Normal traffic with packet drops
print("TEST CASE 1: Normal Traffic and Overflow")
leaky_bucket(10, 3, [5, 8, 4, 6, 2])

# TEST CASE 2: No packet loss
print("TEST CASE 2: No Packet Loss")
leaky_bucket(10, 3, [2, 1, 3, 2, 1])

# TEST CASE 3: Packets exceed bucket capacity
print("TEST CASE 3: Bucket Overflow")
leaky_bucket(5, 2, [8, 1, 7, 0])

# TEST CASE 4: Processing rate is higher than incoming traffic
print("TEST CASE 4: High Processing Rate")
leaky_bucket(10, 5, [1, 2, 1])

# TEST CASE 5: Zero incoming packets
print("TEST CASE 5: Zero Incoming Packets")
leaky_bucket(10, 3, [0, 0, 0])

# TEST CASE 6: Bucket reaches its exact capacity
print("TEST CASE 6: Exact Bucket Capacity")
leaky_bucket(6, 2, [6, 0, 0])

# TEST CASE 7: Large packet burst followed by empty seconds
print("TEST CASE 7: Large Burst and Queue Drain")
leaky_bucket(10, 2, [10, 10, 0, 0])