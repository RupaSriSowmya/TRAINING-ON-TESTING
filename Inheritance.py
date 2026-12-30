""" """ """ class Parent:
    def hello(self):
        print("Hello from Parent class")
class Child(Parent):
    def hello(self):
        print("Hello from Child class")
child = Child()
child.hello()  # Output: Hello from Child class
child.hello()  # Output: Hello from Child class """

""" ======================================================= """
""" 
login----->tester------->(manual tester--------->execute manual tests,automation tester---------->execute automation tests) """

""" class Tester:    
    def __init__(self, tester_id, tester_name):
        print("Tester class constructor")
        self.tester_id=tester_id
        self.tester_name=tester_name
        print("ID:", self.tester_id)
        print("Name:", self.tester_name)
    def login(self):
        print("Login method of Tester class")
    def run(self):
        print("Run method of Tester class")
class ManualTester(Tester):
    def execute_manual_test(self):
        print("Manual tester is working")
    def run(self):
        print("Run method of ManualTester class")
class AutomationTester(Tester):
    def execute_automation_tester(self):
        print("Automation testing is working")
    def run(self):
        print("Run method of AutomationTester class")
manual=ManualTester(101,"Rupa")
manual.login()
manual.execute_manual_test()
manual.run()

automtion=AutomationTester(102,"Rupa")
automtion.login()
automtion.execute_automation_tester()
automtion.run() """

"""======================================================== """ """ """
class BaseTest:
    def __init__(self, test_id, test_name,test_execution,test_status):
        print("Base_test class constructor")
        self.test_id=test_id
        self.test_name=test_name
        self.test_execution=test_execution
        self.test_status=test_status
        print("ID:", self.test_id)
        print("Name:", self.test_name)
        print("Execution:", self.test_execution)
        print("Status:", self.test_status)
class ChatBot(BaseTest):
    def response(self):
        print("ChatBot is responding")


class Rag(BaseTest):
    def response(self):
        print("RAG is retrieving information")


class Agent(BaseTest):
    def response(self):
        print("Agent is performing task")


chat = ChatBot(101, "Chatbot Testing", "Run", "Pass")
rag = Rag(102, "RAG Testing", "Run", "Pass")
agent = Agent(103, "Agent Testing", "Not Run", "Fail")

chat.response()
chat.report()

rag.response()
rag.report()

agent.response()
agent.report()

