
# unit test for control operations
import sys, os

sys.path.append(os.path.abspath('src'))



from control_ops import check_num, run_loop



# Test Case 1: Check positive number logic

print("Test 1 (Positive):", check_num(5) == "Positive")



# Test Case 2: Check loop control (continue & break)

print("Test 2 (Loop Control):", run_loop([1, None, "STOP", 5]) == ["Positive"])



# Test Case 3: Check zero logic

print("Test 3 (Zero Check):", check_num(0) == "Zero")