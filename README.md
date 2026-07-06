# FotoOwl AI Engineer Task

## Overview

This project is an AI-powered cinematic slideshow generator. It accepts a user prompt and a set of images, analyzes the images using the Gemini API, generates a storyboard, creates a Remotion video script, and renders a cinematic MP4 video.

---

## Features

- AI image analysis using Google Gemini
- Prompt understanding and intent extraction
- Automatic storyboard generation
- AI-generated Remotion (React) video
- Cinematic transitions and camera movements
- Automatic MP4 video rendering using Remotion
- Docker support for one-command execution

---

## Tech Stack

- Python 3.12
- Google Gemini API
- Remotion
- React
- Node.js
- Docker
- FFmpeg

---

## Project Structure

```
fotoowl-ai-task/
├── images/
├── output/
├── remotion/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── README.md
└── main.py
```

---

## Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd fotoowl-ai-task
```

### 2. Create a .env file

```
GEMINI_API_KEY=YOUR_API_KEY
```

### 3. Build Docker

```bash
docker compose build
```

### 4. Run the project

```bash
docker compose up
```

---

## Input

- Images inside the `images/` folder
- User prompt

Example:

```
Create a cinematic slideshow with smooth fade transitions.
```

---

## Output

The generated video is saved in:

```
output/final_video.mp4
```

---

## AI Pipeline

1. Image Analysis
2. Prompt Parsing
3. Storyboard Generation
4. Remotion Script Generation
5. Video Rendering

---

## Notes

- Do not commit the `.env` file.
- Keep your API key private.
- The first Docker run may take longer because Chrome and dependencies are downloaded.

---

## Author

Vishal Shinde