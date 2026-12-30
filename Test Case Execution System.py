
class TestCase:
    def __init__(self, test_id, test_name, expected_result, actual_result):
        self.test_id = test_id
        self.test_name = test_name
        self.expected_result = expected_result
        self.actual_result = actual_result

    def run(self):
        if self.expected_result == self.actual_result:
            return "PASS"
        else:
            return "FAIL"

    def report(self):
        return self.test_id + " | " + self.test_name + " | " + self.run()


tc1 = TestCase("TC01", "Valid registration", "Success", "Success")
tc2 = TestCase("TC02", "Invalid email", "Error", "Error")
tc3 = TestCase("TC03", "Empty username", "Error", "Success")
tc4 = TestCase("TC04", "Duplicate email", "Error", "Error")
tc5 = TestCase("TC05", "Valid password", "Success", "Success")

test_cases = [tc1, tc2, tc3, tc4, tc5]

pass_count = 0
fail_count = 0

for tc in test_cases:
    print(tc.report())

    if tc.run() == "PASS":
        pass_count += 1
    else:
        fail_count += 1

print("\nTotal:", len(test_cases))
print("PASS:", pass_count)
print("FAIL:", fail_count)
