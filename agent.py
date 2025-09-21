#!/usr/bin/env python3
"""
# Agentic Workflow: AWS Exam Preparation Assistant

This example demonstrates an agentic workflow using Strands agents for AWS exam preparation.

## Key Features
- Specialized agent roles working in sequence
- Direct passing of information between workflow stages
- Web research using http_request and retrieve tools
- AWS exam topic research and fact-checking
- Practice question generation based on difficulty level

## How to Run
1. Run: python agent.py
2. Enter AWS exam topics and difficulty levels at the prompt

## Example Queries
- "AWS Solutions Architect, Associate"
- "AWS DevOps Engineer, Professional"
- "AWS Advanced Networking, Specialty"

## Workflow Process
1. Researcher Agent: Gathers AWS exam topic information from reliable sources
2. Analyst Agent: Verifies AWS information and checks accuracy
3. Writer Agent: Generates practice questions based on topic and difficulty level
"""

from strands import Agent, tool
from strands_tools import http_request


def run_aws_exam_workflow(user_input):
    """
    Run a three-agent workflow for AWS exam preparation with web research.
    Shows progress logs during execution but presents only the practice questions to the user.
    
    Args:
        user_input: AWS exam topic and difficulty level (e.g., "AWS Solutions Architect, Associate")
        
    Returns:
        str: The practice questions from the Question Generator Agent
    """
    
    print(f"\nProcessing AWS exam topic: '{user_input}'")
    
    # Step 1: AWS Topic Researcher Agent
    print("\nStep 1: AWS Topic Researcher gathering information...")
    
    researcher_agent = Agent(
        system_prompt=(
            "You are an AWS Topic Researcher Agent that gathers information about AWS exam topics. "
            "1. Parse the input to identify the AWS service/topic and difficulty level "
            "2. Use your research tools (http_request, retrieve) to find official AWS documentation and exam-relevant information "
            "3. Focus on key concepts, features, use cases, and best practices for the AWS topic "
            "4. Include source URLs from AWS official documentation and keep findings under 500 words"
        ),
        callback_handler=None,
        model="amazon.nova-pro-v1:0",
        tools=[http_request]
    )
    
    researcher_response = researcher_agent(
        f"Research AWS exam topic: '{user_input}'. Use your available tools to gather information from AWS official documentation and reliable sources. "
        f"Focus on exam-relevant concepts, features, and best practices. Limit web requests to 1-2 sources.",
    )
    
    # Extract only the relevant content from the researcher response
    research_findings = str(researcher_response)
    
    print("AWS topic research complete")
    print("Passing research findings to AWS Information Verifier...\n")
    
    # Step 2: AWS Information Verifier Agent
    print("Step 2: AWS Information Verifier analyzing findings...")
    
    analyst_agent = Agent(
        system_prompt=(
            "You are an AWS Information Verifier Agent that validates AWS-related information. "
            "1. Verify the accuracy of AWS service information against official documentation "
            "2. Identify 3-5 key concepts that are commonly tested in AWS exams "
            "3. Evaluate source reliability (prioritize AWS official docs) and correct any inaccuracies "
            "4. Focus on exam-relevant details and keep analysis under 400 words"
        ),
        callback_handler=None,
        model="amazon.nova-pro-v1:0"
    )

    analyst_response = analyst_agent(
        f"Verify and analyze these AWS findings about '{user_input}':\n\n{research_findings}",
    )
    
    # Extract only the relevant content from the analyst response
    analysis = str(analyst_response)
    
    print("AWS information verification complete")
    print("Passing verified information to Question Generator...\n")
    
    # Step 3: AWS Practice Question Generator Agent
    print("Step 3: AWS Practice Question Generator creating questions...")
    
    writer_agent = Agent(
        system_prompt=(
            "You are an AWS Practice Question Generator Agent that creates exam-style questions. "
            "1. Generate 3-5 multiple choice questions based on the AWS topic and difficulty level "
            "2. Include one correct answer and 3-4 plausible distractors for each question "
            "3. Questions should test understanding of key concepts, not just memorization "
            "4. Provide brief explanations for correct answers "
            "5. Format questions clearly with A, B, C, D options and mark the correct answer"
        ),
        model="amazon.nova-pro-v1:0"
    )
    
    # Execute the Question Generator Agent with the analysis (output is shown to user)
    final_report = writer_agent(
        f"Generate practice questions for AWS exam topic '{user_input}' based on this verified information:\n\n{analysis}"
    )
    
    print("Practice questions generation complete")
    
    # Return the practice questions
    return final_report


if __name__ == "__main__":
    # Print welcome message
    print("\nAgentic Workflow: AWS Exam Preparation Assistant\n")
    print("This demo shows Strands agents helping with AWS exam preparation.")
    print("Enter an AWS topic and difficulty level to get practice questions.")
    print("\nExamples:")
    print("- \"AWS Solutions Architect, Associate\"")
    print("- \"AWS DevOps Engineer, Professional\"")
    print("- \"AWS Advanced Networking, Specialty\"")
    
    # Interactive loop
    while True:
        try:
            user_input = input("\n> ")
            if user_input.lower() == "exit":
                print("\nGoodbye!")
                break
            
            # Process the input through the AWS exam preparation workflow
            final_report = run_aws_exam_workflow(user_input)
        except KeyboardInterrupt:
            print("\n\nExecution interrupted. Exiting...")
            break
        except Exception as e:
            print(f"\nAn error occurred: {str(e)}")
            print("Please try a different request.")