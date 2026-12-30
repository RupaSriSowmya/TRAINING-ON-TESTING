
class ChatTest:
    def __init__(self, test_id, question, expected_keyword, actual_answer):
        self.test_id = test_id
        self.question = question
        self.expected_keyword = expected_keyword
        self.actual_answer = actual_answer

    def run(self):
        if self.expected_keyword.lower() in self.actual_answer.lower():
            return "PASS"
        else:
            return "FAIL"

    def report(self):
        return self.test_id + " | " + self.run()


chat1 = ChatTest("GT01", "What is Python?", "programming", "Python is a programming language")
chat2 = ChatTest("GT02", "What is RAG?", "retrieval", "RAG uses document search")
chat3 = ChatTest("GT03", "What is Java?", "object-oriented", "Java is an object-oriented language")
chat4 = ChatTest("GT04", "What is AI?", "intelligence", "AI simulates human intelligence")
chat5 = ChatTest("GT05", "What is SQL?", "database", "SQL is used for database operations")

chat_tests = [chat1, chat2, chat3, chat4, chat5]

pass_count = 0
fail_count = 0

for chat in chat_tests:
    print(chat.report())

    if chat.run() == "PASS":
        pass_count += 1
    else:
        fail_count += 1

print("\nTotal:", len(chat_tests))
print("PASS:", pass_count)
print("FAIL:", fail_count)
