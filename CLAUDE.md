# CLAUDE.md - AI Assistant Guide

This document provides essential context for AI assistants working with this repository.

## Repository Overview

**Repository**: George111222/George111222
**Status**: New repository (initialized, awaiting project setup)
**Last Updated**: January 2026

---

## Project Structure

*This repository is newly initialized and awaiting project files.*

```
George111222/
├── CLAUDE.md          # AI assistant guidance (this file)
└── .git/              # Git repository metadata
```

### Planned Structure

As the project develops, update this section to reflect the actual structure:

```
George111222/
├── src/               # Source code
│   ├── components/    # Reusable components
│   ├── utils/         # Utility functions
│   └── index.*        # Entry point
├── tests/             # Test files
├── docs/              # Documentation
├── config/            # Configuration files
├── CLAUDE.md          # AI assistant guidance
├── README.md          # Project documentation
├── package.json       # Dependencies (if Node.js)
└── .gitignore         # Git ignore rules
```

---

## Development Workflow

### Getting Started

1. Clone the repository
2. Install dependencies (once configured)
3. Follow the setup instructions in README.md

### Common Commands

*Update this section when build tools are configured:*

| Command | Description |
|---------|-------------|
| `npm install` | Install dependencies |
| `npm run dev` | Start development server |
| `npm run build` | Build for production |
| `npm test` | Run tests |
| `npm run lint` | Run linter |

### Git Workflow

- **Main branch**: `main` (or `master`)
- **Feature branches**: Use descriptive names: `feature/add-user-auth`, `fix/login-bug`
- **Commit messages**: Use conventional commits format:
  - `feat:` New features
  - `fix:` Bug fixes
  - `docs:` Documentation changes
  - `refactor:` Code refactoring
  - `test:` Test additions/changes
  - `chore:` Maintenance tasks

---

## Code Conventions

### General Guidelines

1. **Keep it simple**: Write clear, readable code
2. **DRY principle**: Don't repeat yourself
3. **Single responsibility**: Each function/module should do one thing well
4. **Meaningful names**: Use descriptive variable and function names
5. **Comments**: Comment the "why", not the "what"

### File Naming

- Use lowercase with hyphens for files: `user-service.ts`
- Use PascalCase for component files: `UserProfile.tsx`
- Use `.test.` or `.spec.` suffix for test files

### Code Style

*Configure and document your preferred style guide (ESLint, Prettier, etc.)*

---

## Testing Guidelines

### Test Structure

```
tests/
├── unit/          # Unit tests
├── integration/   # Integration tests
└── e2e/           # End-to-end tests
```

### Testing Practices

- Write tests for new features
- Maintain test coverage above threshold
- Run tests before committing
- Use descriptive test names

---

## Dependencies

*Document key dependencies as they are added:*

### Production Dependencies

| Package | Purpose |
|---------|---------|
| TBD | TBD |

### Development Dependencies

| Package | Purpose |
|---------|---------|
| TBD | TBD |

---

## Environment Configuration

### Environment Variables

*Document required environment variables:*

| Variable | Description | Required |
|----------|-------------|----------|
| TBD | TBD | TBD |

### Configuration Files

- `.env.example` - Template for environment variables
- `.env.local` - Local development (git-ignored)

---

## AI Assistant Instructions

### When Working on This Repository

1. **Read before editing**: Always read files before making changes
2. **Understand context**: Explore related files to understand patterns
3. **Follow conventions**: Match existing code style and patterns
4. **Test changes**: Run tests after modifications
5. **Minimal changes**: Only change what's necessary for the task
6. **Security first**: Never commit secrets or sensitive data

### Common Tasks

#### Adding a New Feature

1. Create a feature branch
2. Implement the feature following existing patterns
3. Add tests for new functionality
4. Update documentation if needed
5. Commit with descriptive message

#### Fixing a Bug

1. Reproduce the issue
2. Identify root cause
3. Implement minimal fix
4. Add test to prevent regression
5. Commit with `fix:` prefix

#### Refactoring

1. Ensure tests exist for affected code
2. Make incremental changes
3. Run tests after each change
4. Keep commits atomic and focused

### What NOT to Do

- Don't make unnecessary changes to unrelated files
- Don't add comments explaining obvious code
- Don't over-engineer solutions
- Don't skip running tests
- Don't commit with generic messages like "fix" or "update"

---

## Project-Specific Notes

*Add project-specific context, gotchas, and important notes here as the project develops.*

### Known Issues

*Document known issues or limitations:*

- None documented yet

### Architecture Decisions

*Record important architecture decisions:*

- None documented yet

---

## Resources

### Documentation

- [README.md](./README.md) - Project overview and setup

### External Links

*Add relevant external documentation links:*

- TBD

---

## Changelog

| Date | Changes |
|------|---------|
| 2026-01-31 | Initial CLAUDE.md created |

---

*This document should be updated as the project evolves. Keep it current to provide accurate guidance for AI assistants.*
