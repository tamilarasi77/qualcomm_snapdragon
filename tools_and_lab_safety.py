
# Qualcomm Snapdragon AI Lab - Week 1
# Approved Tools and Basic Lab Safety

tools = [
    "Python",
    "Visual Studio Code",
    "Git",
    "GitHub",
    "Windows Terminal"
]

print("1. DEVELOPMENT TOOLS")

for tool in tools:
    print("-", tool)

safety_rules = [
    "Keep the computer in a clean and ventilated area.",
    "Avoid eating or drinking near electronic devices.",
    "Do not touch exposed electrical wires.",
    "Shut down the computer properly.",
    "Keep software and security updates enabled.",
    "Use trusted software sources.",
    "Do not connect unknown USB devices.",
    "Back up important project files."
]

print("\n2. BASIC COMPUTER SAFETY RULES")

for index, rule in enumerate(safety_rules, start=1):
    print(index, ".", rule)

digital_safety = [
    "Use strong and unique passwords.",
    "Never share passwords or OTPs.",
    "Avoid suspicious links and attachments.",
    "Enable two-factor authentication.",
    "Protect personal information online."
]

print("\n3. DIGITAL SAFETY PRACTICES")

for index, rule in enumerate(digital_safety, start=1):
    print(index, ".", rule)

print("\n4. TOOL AND SAFETY REVIEW COMPLETED")
print("Total Development Tools:", len(tools))
print("Total Computer Safety Rules:", len(safety_rules))
print("Total Digital Safety Practices:", len(digital_safety))
