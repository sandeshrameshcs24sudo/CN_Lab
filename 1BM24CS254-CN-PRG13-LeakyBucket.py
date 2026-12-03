"""
=============================================================================
B.M.S. COLLEGE OF ENGINEERING, BENGALURU-19
(Autonomous College Affiliated to VTU)
Department of Computer Science and Engineering
Computer Networks Laboratory (Cycle 2 - Part B)

Program 13: Leaky Bucket Congestion Control / Traffic Shaping Algorithm
Student Name : Sharan S
USN          : 1BM24CS264
Section      : 5J
=============================================================================
"""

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


if __name__ == "__main__":
    print("=" * 65)
    print("CN LAB - PROGRAM 13: LEAKY BUCKET CONGESTION CONTROL ALGORITHM")
    print("USN: 1BM24CS264 | Student: Sharan S | Section: 5J")
    print("=" * 65 + "\n")

    # TEST CASE 1: Normal traffic with packet drops
    print("TEST CASE 1: Normal Traffic and Overflow")
    leaky_bucket(10, 3, [5, 8, 4, 6, 2])

    # TEST CASE 2: No packet loss
    print("TEST CASE 2: No Packet Loss")
    leaky_bucket(10, 3, [2, 1, 3, 2, 1])

    # TEST CASE 3: Packets exceed bucket capacity
    print("TEST CASE 3: Bucket Overflow")
    leaky_bucket(5, 2, [8, 1, 7, 0])
