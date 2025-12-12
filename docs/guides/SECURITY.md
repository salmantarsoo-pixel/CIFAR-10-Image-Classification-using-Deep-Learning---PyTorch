# Security Policy

## Reporting Security Issues

If you discover a security vulnerability in this project, please **do not** open a public issue. Instead, please email:

**Email:** salman.tarsoo@gmail.com

Please include:
- Description of the vulnerability
- Steps to reproduce (if applicable)
- Potential impact
- Suggested fix (if you have one)

We will investigate and respond as soon as possible.

## Supported Versions

Security updates are provided for:
- Latest version of the main branch

Older versions may not receive updates.

## Dependencies Security

This project uses the following main dependencies:
- **torch** - Always use the latest stable version
- **torchvision** - Keep synchronized with torch version
- **numpy, matplotlib, seaborn, scikit-learn** - Updated regularly

We recommend:
1. Keep PyTorch updated: `pip install --upgrade torch torchvision`
2. Regularly update all dependencies: `pip install --upgrade -r requirements.txt`
3. Use virtual environments to isolate dependencies
4. Review dependency licenses and security advisories

## General Security Best Practices

When using this code:
- **Validate inputs** if processing external data
- **Protect model weights** - they can be sensitive
- **Be cautious with public datasets** - verify source authenticity
- **Use HTTPS** for downloading datasets
- **Keep credentials secure** - never commit API keys or passwords

## Data Privacy

This project works with CIFAR-10, a public dataset. However, if you're:
- Training on custom/sensitive data
- Deploying models in production
- Sharing results publicly

Please ensure:
- Compliance with data protection regulations (GDPR, etc.)
- Proper data anonymization if needed
- Secure storage of trained models
- Appropriate licensing and permissions

## Third-Party Tools

This project may interact with:
- GitHub (for version control)
- PyPI (for package installation)
- PyTorch Hub (for pre-trained models)

Use reputable sources and verify package signatures when downloading.

## Acknowledgments

Thank you for helping keep this project secure!

---

**Last Updated:** December 2025
