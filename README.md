# BenssHelpTools

A Discord bot that fetches cryptocurrency candlestick data from Bybit and renders it as an image.

## Features
- **!chart <SYMBOL> <TF>**: Generate a candlestick chart (e.g., `!chart BTC 15m`).
- **!price <SYMBOL>**: Get the current price of a symbol.
- **!help**: List available commands.

## Setup

### Prerequisites
- Docker & Docker Compose
- A Discord Bot Token

### Installation

1.  Clone the repository (or download the files).
2.  Copy `.env.example` to `.env`:
    ```bash
    cp .env.example .env
    ```
3.  Edit `.env` and add your **DISCORD_TOKEN**.

### Running with Docker

```bash
cd docker
docker-compose up --build -d
```

### Running Locally (Python)

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
2.  Run the bot:
    ```bash
    python bot/main.py
    ```

## Project Structure
- `bot/`: Source code.
- `docker/`: Docker configuration.
- `assets/`: Generated charts.
