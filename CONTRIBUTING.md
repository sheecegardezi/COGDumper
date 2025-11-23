# Contributing to WebTraffic Monitor

Thank you for your interest in contributing to WebTraffic Monitor! We welcome contributions from the community.

## How to Contribute

### Reporting Bugs

- Use the GitHub Issues page to report bugs
- Describe the bug in detail
- Include steps to reproduce
- Include your environment details (OS, Python version, etc.)

### Suggesting Features

- Open an issue with the "feature request" label
- Clearly describe the feature and its use case
- Explain how it aligns with the project's privacy-first philosophy

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature-name`)
3. Make your changes
4. Write or update tests as needed
5. Ensure all tests pass
6. Commit your changes with clear commit messages
7. Push to your fork
8. Open a Pull Request

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions small and focused

### Testing

- Write tests for new features
- Ensure existing tests pass
- Aim for good test coverage

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/webtraffic-monitor.git
cd webtraffic-monitor

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the development server
cd backend
python -m uvicorn app.main:app --reload
```

## Questions?

Feel free to open an issue for any questions or clarifications.
