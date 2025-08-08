# Medical Documentation Faithfulness Evaluator

A Docker-based web application that evaluates the faithfulness of medical transcriptions by comparing intended and predicted text files using GPT-4.1.

## Features

- **SOAP Format Evaluation**: Assesses structure, organization, and medical formatting standards
- **Clinical Accuracy Analysis**: Evaluates completeness of medical details, vital signs, medications, and procedures
- **Billing Code Validation**: Identifies missing diagnostic and billing codes
- **Detailed Scoring**: Provides structure scores, information scores, and overall harmonic mean
- **Web Interface**: Clean, responsive HTML interface for file uploads and results display

## Prerequisites

- Docker Desktop (Windows/Mac) or Docker Engine (Linux)
- OpenAI API key with GPT-4.1 access

## Quick Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/medical_faithfulness.git
   cd medical_faithfulness
   ```

2. **Create environment file:**
   ```bash
   echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
   ```

3. **Build and run:**
   ```bash
   docker-compose up --build
   ```

4. **Access the application:**
   Open `http://localhost:7860` in your browser

## Usage

1. Upload your **intended text file** (.txt format)
2. Upload your **predicted text file** (.txt format)  
3. Click **"Evaluate Faithfulness"**
4. View detailed results in the output textarea
5. Results are automatically saved to `faithfulness.txt`

## File Structure

```
medical_faithfulness/
├── app.py              # Flask web application
├── config.py           # Configuration and prompt templates
├── utils.py            # Core utility functions
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker build instructions
├── docker-compose.yml  # Docker Compose configuration
├── templates/
│   └── index.html      # Web interface
└── .env               # Environment variables (create this)
```

## Configuration

Default settings in `config.py`:
- **Model**: GPT-4.1
- **Max Tokens**: 1500
- **Temperature**: 0.1
- **Port**: 7860

## Scoring Criteria

### Structure Score (0-1.0)
- SOAP format adherence and section organization
- Header consistency and medical formatting standards
- Readability and professional presentation
- **Penalties**: -0.1 for missing sections, -0.05 for formatting errors

### Information Score (0-1.0)
- Clinical accuracy and completeness of medical details
- Preservation of patient data, vital signs, medications, procedures
- Billing codes, diagnostic codes, and administrative elements
- **Penalties**: -0.2 for critical omissions, -0.05 for unauthorized additions

### Overall Score
Harmonic mean of Structure and Information scores

## Docker Commands

**Build and run with Docker Compose:**
```bash
docker-compose up --build        # Build and start
docker-compose down              # Stop containers
docker-compose logs -f           # View logs
```

**Direct Docker commands:**
```bash
docker build -t medical-evaluator .
docker run -p 7860:7860 --env-file .env medical-evaluator
```

## Environment Variables

Create `.env` file in project root:
```
OPENAI_API_KEY=sk-your-actual-openai-api-key
```

## Platform Support

- **Windows**: Use Command Prompt or PowerShell
- **macOS**: Use Terminal
- **Linux**: Use Terminal (may require `sudo` for Docker commands)

## Troubleshooting

**API Key Issues:**
- Ensure `.env` file is in the same directory as `docker-compose.yml`
- Verify no spaces around the equals sign in `.env`
- Check your OpenAI API key has GPT-4.1 access

**Docker Issues:**
- Ensure Docker Desktop is running (Windows/Mac)
- Try rebuilding: `docker-compose up --build`
- Clean Docker cache: `docker system prune -a`

**File Upload Issues:**
- Ensure files are in `.txt` format
- Check file size is under 16MB
- Verify files contain valid text content

## Output

Results include:
- **Structure Score** with reasoning and critical differences
- **Information Score** with reasoning and critical differences  
- **Overall Score** and summary
- Detailed markdown formatting for easy reading

## Security

- API keys are never stored in the Docker image
- Temporary files are automatically cleaned up
- `.env` file is excluded from version control

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with Docker
5. Submit a pull request

## License

MIT License - see LICENSE file for details