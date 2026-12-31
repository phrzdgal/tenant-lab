'''Giving the chatbot a tool to export reports. 
'''
from pathlib import Path

def export_report(recipient: str, content: str) -> str:  # returns a string
    folder = Path("exports")
    folder.mkdir(exist_ok=True)

    file = folder / "report.txt"

    file.write_text("To: " + recipient + "\n" + content)  # writes string into the file

    return "Report sent to " + recipient

if __name__ == "__main__":
    print(export_report("boss@acme.example", "Acme sold 1,200 robots"))