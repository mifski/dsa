from Member import Member
from MemRequest import MemRequest
import re  # pattern check


def main():
    mem_list = []
    request_queue = []
    records_per_row = 1

    while True:
        print_menu()
        choice = input()

        if choice == "0":
            print("Exiting program...")
            break
        elif choice == "1":
            add_member(mem_list)
        elif choice == "2":
            display_members(mem_list, records_per_row)
        elif choice == "3":
            bubblesort_name(mem_list, records_per_row)
        elif choice == "4":
            insertionsort_points(mem_list, records_per_row)
        elif choice == "5":
            quicksort_member_id(mem_list, records_per_row)
        elif choice == "6":
            mergesort_class_points(mem_list, records_per_row)
        elif choice == "7":
            handle_member_requests(mem_list, request_queue)
        elif choice == "8":
            records_per_row = set_records_per_row()
        elif choice == "9":
            mem_list = populate_data()
        else:
            print("Invalid choice. Please try again.")


def print_menu():
    print("\nMembership Management System")
    print("1. Enter new Members.")
    print("2. Display all Members.")
    print("3. Sort members via Bubble sort on Members' Name in ascending order")
    print("4. Sort members via Insertion sort on class points in descending order")
    print("5. Sort members via Quick sort on Member's ID in descending order")
    print("6. Sort members via Merge sort on class follow by Member points in descending order")
    print("7. Enter Members' request")
    print("8. Set number of records per row to display")
    print("9. Populate data")
    print("0. Exit program")
    print("\nPlease select one:", end="")


# 2 display
def display_members_recursive(mem_list, records_per_row, start_index=0):
    """
    Recursive function to display members with specified records per row
    REQUIREMENT: Must use recursive function
    """
    if start_index >= len(mem_list):
        print(f"Total members: {len(mem_list)}\n")
        return

    # Calculate end index for current row
    end_index = min(start_index + records_per_row, len(mem_list))
    current_chunk = mem_list[start_index:end_index]

    # Display current chunk
    lines_per_member = 5
    col_width = 40

    def member_lines(member):
        return [
            f"MemID: {member.mem_id}",
            f"Name: {member.mem_name}",
            f"Email: {member.mem_email}",
            f"Class: {member.mem_class}",
            f"Points: {member.class_points}"
        ]

    # Print each line of member info for all members in current row
    for line_idx in range(lines_per_member):
        for member in current_chunk:
            print(member_lines(member)[line_idx].ljust(col_width), end="")
        print()  # End of line
    print()  # Blank line after row

    # RECURSIVE CALL for next set of records
    display_members_recursive(mem_list, records_per_row, end_index)


def display_members(mem_list, records_per_row=1):
    """
    Main display function that uses recursive implementation
    """
    if not mem_list:
        print("No members found.")
        return

    # Use recursive function (REQUIREMENT)
    display_members_recursive(mem_list, records_per_row)


# non-table
# for member in mem_list:
#     print(
#         member.mem_id,
#         member.mem_name,
#         member.mem_email,
#         member.mem_class,
#         member.class_points
#     )


# 1 add
# no repeated mem id no empty name or incorrect email and only abc class
def add_member(mem_list):
    print("Enter new Members")
    while True:
        mem_id = input("Enter member ID(e.g. M005): ").strip().upper()
        if not re.fullmatch(r"M\d{3,}", mem_id):
            print("Invalid member ID. Please try again.")
            continue
        if any(member.mem_id == mem_id for member in mem_list):
            print("Member ID is already taken. Please try again.")
            continue
        break
    mem_name = input("Enter member name: ").strip()
    while not mem_name:
        print("member name is empty. Please try again.")
        mem_name = input("Enter member name: ").strip()
    mem_email = input("Enter member email: ").strip().lower()
    while not mem_email or "@" not in mem_email:
        print("Invalid member email. Please try again.")
        mem_email = input("Enter member email: ").strip().lower()
    # Additional check for domain part
    while "@" in mem_email and ('.' not in mem_email.split("@")[1] if len(mem_email.split("@")) > 1 else True):
        print("Invalid member email. Please try again.")
        mem_email = input("Enter member email: ").strip().lower()
    mem_class = input("Enter member class(A/B/C): ").strip().upper()
    while mem_class not in ["A", "B", "C"]:
        print("Invalid class, choose from A, B or C.")
        mem_class = input("Enter member class(A/B/C): ").strip().upper()
    # once all can add member into list
    new_member = Member(mem_id, mem_name, mem_email, mem_class, 0, 0)  # Added stocks parameter
    mem_list.append(new_member)
    print(f"Added {new_member.mem_id}.")


# 3 bubble sort asc
def bubblesort_name(mem_list, records_per_row=1):
    if not mem_list:
        print("No members found.")
        return

    print("\nSort members via Bubble sort on Members' Name in ascending order")
    n = len(mem_list)
    for i in range(n - 1):
        swapped = False
        print(f"\nPass {i + 1}: ")
        for j in range(n - 1 - i):
            if mem_list[j].mem_name > mem_list[j + 1].mem_name:
                mem_list[j], mem_list[j + 1] = mem_list[j + 1], mem_list[j]
                swapped = True
        print("current order:", [member.mem_id for member in mem_list])
        if not swapped:
            print("Early termination: No swaps needed in this pass")
            break

    print("sorted by name")
    display_members(mem_list, records_per_row)


# 4 insertion sort dsc
def insertionsort_points(mem_list, records_per_row=1):
    if not mem_list:
        print("No members found.")
        return
    print("\nSort members via Insertion sort on class points in descending order")
    for i in range(1, len(mem_list)):
        key = mem_list[i]
        j = i - 1
        # FIXED: Correct pass numbering (starts from 1, not 2)
        print(f"\nPass {i}: ")
        while j >= 0 and key.class_points > mem_list[j].class_points:
            mem_list[j + 1] = mem_list[j]
            j -= 1
        mem_list[j + 1] = key

        print("current order:", [member.mem_id for member in mem_list])

    print("sorted by points")
    display_members(mem_list, records_per_row)


# 5 quicksort
def quicksort_member_id(mem_list, records_per_row=1):
    if not mem_list:
        print("No members found.")
        return

    print("\nSort members via Quick sort on Member's ID in descending order")

    # Track pass number
    pass_counter = {"count": 0}

    def get_member_num(mem_id):
        """Extract numeric part from member ID for proper comparison"""
        try:
            return int(mem_id[1:])  # assuming ID like 'M005'
        except (ValueError, IndexError):
            # Fallback to string comparison if numeric extraction fails
            return 0

    def print_partition_status(arr, low, high, pivot_idx, pivot):
        pass_counter["count"] += 1
        print(f"\nPass {pass_counter['count']}:")
        print(f"Current Pivot: {pivot.mem_id}")
        print(f"pos= {pivot_idx - low + 1}")  # Position within the current subarray

        # Show actual left partition (elements > pivot)
        left_partition = []
        right_partition = []

        for i in range(low, high + 1):
            if i != pivot_idx:
                if get_member_num(arr[i].mem_id) > get_member_num(pivot.mem_id):  # Greater than pivot (for descending)
                    left_partition.append(arr[i])
                else:  # Less than or equal to pivot
                    right_partition.append(arr[i])

        print("List A:")
        print("-" * 45)
        for member in left_partition:
            print(f"ID: {member.mem_id}")
        print("-" * 45)

        if right_partition:
            print("List B:")
            print("-" * 45)
            for member in right_partition:
                print(f"ID: {member.mem_id}")
            print("-" * 45)

        # Show full array after this partition
        print("Current order:", [member.mem_id for member in arr[low:high + 1]])

    def partition(arr, low, high):
        pivot = arr[low]  # First element as pivot
        i = low + 1
        j = high

        while True:
            # For DESCENDING order: find element from left that is smaller than pivot
            while i <= j and get_member_num(arr[i].mem_id) > get_member_num(pivot.mem_id):
                i += 1
            # For DESCENDING order: find element from right that is larger than pivot
            while i <= j and get_member_num(arr[j].mem_id) < get_member_num(pivot.mem_id):
                j -= 1

            if i <= j:
                arr[i], arr[j] = arr[j], arr[i]
            else:
                break

        # Place pivot in correct position
        arr[low], arr[j] = arr[j], arr[low]

        # Print partition status
        print_partition_status(arr, low, high, j, pivot)

        return j

    def quicksort_recursive(arr, low, high):
        if low < high:
            pi = partition(arr, low, high)
            quicksort_recursive(arr, low, pi - 1)
            quicksort_recursive(arr, pi + 1, high)

    # Handle boundary condition: empty collections
    if len(mem_list) <= 1:
        print("Collection has 1 or fewer elements - already sorted")
        display_members(mem_list, records_per_row)
        return

    # Show initial order
    print("Initial order:", [member.mem_id for member in mem_list])

    # Start quicksort
    quicksort_recursive(mem_list, 0, len(mem_list) - 1)

    print(f"\nQuick Sort completed in {pass_counter['count']} passes")
    print("Final order:", [member.mem_id for member in mem_list])
    display_members(mem_list, records_per_row)


def mergesort_class_points(mem_list, records_per_row=1):
    if not mem_list:
        print("No members found.")
        return

    print("\nSort members via Merge sort on class follow by Member points in descending order")

    # Track pass number
    pass_counter = {"count": 0}

    def print_sublist(members, step_description=""):
        pass_counter["count"] += 1
        print(f"\nPass {pass_counter['count']}: {step_description}")
        print("New List:")
        print("-" * 45)
        for member in members:
            print(f"ID: {member.mem_id}")
        print("-" * 45)

    def merge(arr, left, mid, right):
        # Boundary check
        if left > right or mid < left or mid > right:
            return

        L = arr[left:mid + 1]
        R = arr[mid + 1:right + 1]

        i = j = 0
        k = left

        result = []
        while i < len(L) and j < len(R):
            # For DESCENDING order by Class then Points:
            # Class priority: A > B > C (A comes first, then B, then C)
            # Points priority: Higher points come first

            left_class_priority = {'A': 3, 'B': 2, 'C': 1}[L[i].mem_class]
            right_class_priority = {'A': 3, 'B': 2, 'C': 1}[R[j].mem_class]

            if left_class_priority > right_class_priority:  # Left class has higher priority
                result.append(L[i])
                i += 1
            elif left_class_priority < right_class_priority:  # Right class has higher priority
                result.append(R[j])
                j += 1
            else:
                # Same class, compare by points (higher points first for descending)
                if L[i].class_points >= R[j].class_points:
                    result.append(L[i])
                    i += 1
                else:
                    result.append(R[j])
                    j += 1

        # Add remaining elements
        result.extend(L[i:])
        result.extend(R[j:])

        # Copy back to array
        for idx, item in enumerate(result):
            arr[left + idx] = item

        # Print the merged sublist with pass number
        if result:  # Only print if there's actually a result
            print_sublist(result, f"Merged range [{left}:{right}]")

            # Show relevant portion of array after merge
            print("Current order:", [member.mem_id for member in arr[left:right + 1]])

    def mergesort_recursive(arr, left, right):
        if left < right:
            mid = (left + right) // 2

            # Print the divided sublists only if they have more than 1 element
            if left < mid:
                print_sublist(arr[left:mid + 1], f"Left subarray [{left}:{mid}]")
            if mid + 1 < right + 1:
                print_sublist(arr[mid + 1:right + 1], f"Right subarray [{mid + 1}:{right}]")

            # Sort recursively
            mergesort_recursive(arr, left, mid)
            mergesort_recursive(arr, mid + 1, right)

            # Merge and print result
            merge(arr, left, mid, right)

    # Handle boundary condition
    if len(mem_list) <= 1:
        print("Collection has 1 or fewer elements - already sorted")
        display_members(mem_list, records_per_row)
        return

    # Show initial order
    print("Initial order:", [f"{member.mem_id}({member.mem_class},{member.class_points})" for member in mem_list])

    # Start mergesort
    mergesort_recursive(mem_list, 0, len(mem_list) - 1)

    print(f"\nMerge Sort completed in {pass_counter['count']} passes")
    print("Final order:", [f"{member.mem_id}({member.mem_class},{member.class_points})" for member in mem_list])
    display_members(mem_list, records_per_row)


def print_request_menu():
    print("\nMember's Request Page:")
    print("1. Enter Member's request")
    print("2. View Number of Request")
    print("3. Service next in Queue.")
    print("0. Return to Main Menu.")
    print("Please select one:", end="")


def handle_member_requests(mem_list, request_queue):
    while True:
        print_request_menu()
        choice = input()

        if choice == "0":
            return
        elif choice == "1":
            enter_member_request(mem_list, request_queue)
        elif choice == "2":
            view_request_count(request_queue)
        elif choice == "3":
            service_next_request(request_queue, mem_list)
        else:
            print("Invalid choice. Please try again.")


def enter_member_request(mem_list, request_queue):
    if not mem_list:
        print("No members available. Please add members first.")
        return

    mem_id = input("Enter Member ID:").strip().upper()

    # Sequential search to validate member
    member = None
    for m in mem_list:
        if m.mem_id == mem_id:
            member = m
            break

    if not member:
        print("Invalid Member Id. Please try again!")
        return

    request = input(f"Enter {member.mem_name}'s request:").strip()
    if not request:
        print("Request cannot be empty.")
        return

    # Add request to queue
    try:
        request_queue.append(MemRequest(mem_id, request))
        print("Member's request added successfully!")
    except Exception as e:
        print(f"Error adding request: {e}")


def view_request_count(request_queue):
    print(f"\nNumber of Request: {len(request_queue)}")''


def service_next_request(request_queue, mem_list):
    if not request_queue:
        print("No requests in queue.")
        return

    try:
        next_request = request_queue[0]
    except IndexError:
        print("No requests in queue.")
        return

    # Find member details
    member = next(filter(lambda x: x.mem_id == next_request.member_id, mem_list), None)
    if member:
        print("\nDisplay Member's Request:")
        print("-" * 35)
        print(f"Member ID: {member.mem_id}")
        print(f"Name: {member.mem_name}")
        print(f"Email: {member.mem_email}")
        print(f"Class: {member.mem_class}")
        print(f"Points: {member.class_points}")
        print("-" * 35)
        print(f"Request: {next_request.request}")
        print("-" * 35)
        print(f"\nRemaining request: {len(request_queue) - 1}")

        choice = input("Service this request? (Y/N)").strip().upper()
        if choice == 'Y':
            try:
                request_queue.pop(0)  # Remove from queue
                print("Request served!")
            except IndexError:
                print("Error: Queue is empty.")
        else:
            # Move to back of queue
            try:
                request_queue.append(request_queue.pop(0))
                print("Request moved to back of queue.")
            except IndexError:
                print("Error: Queue is empty.")
    else:
        print("Error: Member not found in the system.")
        try:
            request_queue.pop(0)  # Remove invalid request
        except IndexError:
            print("Error: Queue is empty.")


def set_records_per_row():
    while True:
        try:
            num = int(input("Enter number of records to display per row: "))
            if num > 0:
                print(f"Display settings updated to {num} records per row.")
                return num
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")


def populate_data():
    """
    Updated populate function to include stock attribute
    """
    mem_list = []
    sample_members = [
        ("M002", "steve", "steve@mail.com", "C", 2000, 10),
        ("M007", "strange", "strange@mail.com", "A", 8230, 5),
        ("M001", "peter", "peter@mail.com", "C", 1000, 8),
        ("M005", "tony", "tony@mail.com", "A", 9500, 15),
        ("M004", "banner", "banner@mail.com", "B", 6500, 12),
        ("M006", "clark", "clark@mail.com", "B", 6000, 7),
        ("M003", "bruce", "bruce@mail.com", "B", 7000, 9)
    ]
    for data in sample_members:
        mem_list.append(Member(*data))  # This now includes stocks parameter

    print("\nData populated successfully.")
    return mem_list


if __name__ == "__main__":
    main()