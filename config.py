"""Configuration file for medical documentation faithfulness evaluator."""

FAITHFULNESS_PROMPT_TEMPLATE = """
    You are a medical documentation evaluator. 
    You will compare the predicted report against the intended report and provide the following scores:

    SCORING CRITERIA:
    1. Structure Score (0-1): Evaluate organization, formatting, section headers, readability
    2. Information Score (0-1): Evaluate accuracy, completeness, medical details preservation
    3. You will identify critical sections. Any omissions should be heavily penalized i.e with a decrease of 0.1-0.2. 
    4. Any additions to predicted will be clearly mentioned but not that heavily penalized i.e a decrease of 0.25-0.5.
    5. The overall score will be harmonic mean of information score and structure score. 
     
    For glaring discrepancies, you will clearly highlight the exact sections. 

    OUTPUT FORMAT:
    Structure Score: X.X
    Reasoning: [Brief explanation]
    Critical Differences: [Specific Instances]

    Information Score: X.X  
    Reasoning: [Brief explanation]
    Critical Differences: [Specific Instances]

    Overall Score: X.X

    <Missing information in example>
    If billing codes are clearly mentioned in intended text but missing from predicted text, you will highlight this properly.
    </Missing information in example>

    <Example Output>:
    Structure Score: x.xx
    Reasoning: Clear SOAP sections with proper headers, good formatting, minor bullet point inconsistencies
    Critical Differences: any glaring discrepancies in structure

    Information Score: x.xx
    Reasoning: Most clinical details preserved accurately, missed timing details and NIH score specifics
    Critical Differences: any glaring discrepancies in information
    Overall Score: x.xx
    </Example Output>:
    INTENDED TEXT:
    {intended_text}

    PREDICTED TEXT:
    {predicted_text}
    Give your output in markdown format. Keep it as brief as possible without excluding essential stuff. 
    """

# API Configuration
OPENAI_MODEL = "gpt-4.1"
MAX_TOKENS = 1500
TEMPERATURE = 0.1

# File Configuration
OUTPUT_FILE = "faithfulness.txt"
SUPPORTED_FILE_TYPES = [".txt"]

# Gradio Configuration
GRADIO_PORT = 7860
GRADIO_TITLE = "Medical Documentation Faithfulness Evaluator"
GRADIO_DESCRIPTION = "Upload intended and predicted text files to evaluate faithfulness. Results are automatically saved to faithfulness.txt"
TEXTBOX_LINES = 20
TEXTBOX_MAX_LINES = 30