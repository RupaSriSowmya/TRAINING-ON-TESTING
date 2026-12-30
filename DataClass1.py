from dataclasses import dataclass
@dataclass
class bug:
    bug_id:int
    summary:str
    severity:str
bug=bug(110,"Login button not working","High")
print(bug.bugid)
print(bug.summary)