# Contributing to HEX FRAMEWORK X

Thank you for your interest in contributing to HEX FRAMEWORK X! This document provides guidelines and information about how to contribute to this project.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment. Be constructive in your feedback and welcoming to all contributors.

## How to Contribute

### Reporting Bugs

1. Check existing issues to avoid duplicates
2. Use the bug report template
3. Include:
   - Clear description of the bug
   - Steps to reproduce
   - Expected vs actual behavior
   - System information (OS, Python version)
   - Relevant logs or screenshots

### Suggesting Enhancements

1. Check existing feature requests
2. Use the feature request template
3. Describe the enhancement clearly
4. Explain why it would be useful
5. Provide examples if possible

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Follow coding standards (PEP 8)
5. Add tests if applicable
6. Update documentation
7. Commit your changes (`git commit -m 'Add amazing feature'`)
8. Push to the branch (`git push origin feature/amazing-feature`)
9. Open a Pull Request

### Coding Standards

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and modular
- Write clean, readable code
- Comment complex logic

### Testing

- Test your changes thoroughly
- Ensure existing tests pass
- Add new tests for new features
- Test on both Kali Linux and Termux if possible

### Documentation

- Update README for new features
- Add inline code comments
- Update CHANGELOG for significant changes
- Document new functions with docstrings

## Development Setup

1. Fork and clone the repository
2. Create a virtual environment: `python3 -m venv venv`
3. Activate virtual environment:
   - Linux: `source venv/bin/activate`
   - Termux: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Make changes and test

## Project Structure

```
hex-framework-x/
├── hex_framework.py          # Main application file
├── requirements.txt          # Python dependencies
├── install.sh               # Installation script
├── README.md                # Main documentation
├── LICENSE                  # MIT License
├── .gitignore              # Git ignore rules
├── CHANGELOG.md            # Version history
├── CONTRIBUTING.md         # This file
├── logs/                   # Log files directory
├── output/                 # Output files directory
└── cache/                  # Cache files directory
```

## Feature Guidelines

### Acceptable Features
- New OSINT modules
- Additional platform integrations
- Enhanced UI/UX improvements
- Performance optimizations
- Bug fixes
- Documentation improvements
- Security enhancements

### Unacceptable Features
- Unauthorized access capabilities
- Privacy violations
- Illegal activities
- Malicious code
- Backdoors or exploits

## Review Process

1. All pull requests are reviewed by maintainers
2. Feedback may be requested
3. Changes may be requested before merge
4. Larger changes may require multiple iterations
5. Approval from at least one maintainer required

## Recognition

Contributors will be credited in:
- README.md (Team Credits section)
- Release notes
- Contributing.md (Acknowledgments section)

## Questions?

- Open an issue for questions
- Join discussions in GitHub Discussions
- Contact maintainers through issues

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to HEX FRAMEWORK X! 🎆