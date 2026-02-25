# Iranian National Code Validator 🇮🇷

A simple and elegant Python tool to validate Iranian National Code (کد ملی) with colorful CLI interface.

## ✨ Features

- ✅ Validates 10-digit Iranian National Codes
- 🎨 Colorful output using Colorama
- 🖥️ Clean and modern CLI interface
- 🔄 Continuous validation until user exits
- 🧹 Automatic cleanup of spaces and dashes
- ⌨️ Exit anytime with `exit` command or `Ctrl+C`

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/mehdirzfx/national-code-checker.git
cd national-code-checker
```

2. Install required packages:
```bash
pip install colorama art
```

## 📋 Requirements

- Python 3.6+
- colorama
- art

## 💻 Usage

Run the program:
```bash
python main.py
```

Then simply enter Iranian national codes to validate:
```
🔢 Enter national code: 1234567890
✅ National code 1234567890 is VALID ✓

🔢 Enter national code: 123456789
❌ National code 123456789 is INVALID ✗
```

Type `exit` or press `Ctrl+C` to quit.

## 🔧 How It Works

The validation algorithm:
1. Removes spaces and dashes from input
2. Checks if input is 10 digits
3. Calculates control digit using modulus 11 algorithm
4. Compares with the last digit

## 📝 Example

```python
from validator import validate_national_code

# Validate single code
if validate_national_code("1234567890"):
    print("Valid code!")
else:
    print("Invalid code!")
```

## 🎯 Output Colors

- 🟢 **Green**: Valid national code
- 🔴 **Red**: Invalid national code
- 🔵 **Cyan**: Input prompt
- 🟡 **Yellow**: Exit messages
- ⚪ **White**: Separators and info

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!