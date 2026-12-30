from dataclasses import dataclass
@dataclass
class TestCase:
    test_id:int
    test_title:str
    expected_result:str
    actual_result:str
    status:str
test_cases=[
    TestCase(101,"Login button not working","Login successful","Login failed","Fail"),
    TestCase(102,"Logout button not working","Logout successful","Logout successful","Pass"),
]
for test in test_cases:
    print(test)