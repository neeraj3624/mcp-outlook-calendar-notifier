# MCP Outlook Calendar Notifier

A Python-based MCP (Model Context Protocol) client that fetches user context, retrieves upcoming Outlook calendar events, and sends email notifications with schedule summaries.

## 📋 Overview

This application integrates with two MCP servers to:
1. **Fetch user context** (email address) from a context MCP server
2. **Access Outlook calendar** via the Outlook MCP server to get upcoming events
3. **Send email notifications** summarizing the user's weekly schedule

## 🏗️ Architecture

## ✨ Features

- 🔐 **User Context Retrieval**: Fetches user email from a context MCP server
- 📅 **Calendar Integration**: Pulls upcoming events from Outlook via MCP
- 📧 **Email Notifications**: Sends formatted schedule summaries via SMTP
- ⏰ **Scheduled Execution**: Automatic weekly runs (configurable)
- 🧩 **Modular Design**: Easy to extend and modify components

## 📦 Prerequisites

- Python 3.8 or higher
- `uv` package manager (recommended) or `pip`
- Node.js and npm (for Outlook MCP server)
- Azure App Registration with appropriate permissions
- SMTP server access (Gmail, Outlook, etc.)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd mcp-outlook-client

# Using uv (recommended)
uv init
uv add "mcp[cli]" python-dotenv apscheduler

# OR using pip
pip install "mcp[cli]" python-dotenv apscheduler