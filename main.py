#!/usr/bin/env python3
"""Simple CLI for AI-powered task extraction and printing."""

import os
import sys
from dotenv import load_dotenv
from src.task_card_generator import (
    create_task_image,
    create_task_pdf,
    get_task_from_ai,
    parse_ai_response,
    print_to_thermal_printer,
)
from src.task_card_generator.html_generator import create_task_html_image

# Load environment variables
load_dotenv()


def validate_setup():
    """Quick validation of essential requirements."""
    missing_requirements = []
    
    # Check OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        missing_requirements.append("OPENAI_API_KEY environment variable")
    
    # Check if we can import essential modules
    try:
        from src.task_card_generator import get_task_from_ai
    except ImportError as e:
        missing_requirements.append(f"Task generator module: {e}")
    
    if missing_requirements:
        print("❌ Setup validation failed:")
        for req in missing_requirements:
            print(f"   - Missing: {req}")
        print("\n💡 Run 'python setup_validation.py' for detailed setup check")
        return False
    
    return True

def get_user_input():
    """Get task description from user with better prompts."""
    print("\nDescribe the task you need to complete:")
    print("💡 Examples:")
    print("   - 'Review the quarterly budget report'")
    print("   - 'Call dentist to schedule appointment'") 
    print("   - 'Prepare presentation for Monday meeting'")
    print()
    
    while True:
        task_description = input(">> ").strip()
        
        if not task_description:
            print("⚠️  Please enter a task description (or 'quit' to exit)")
            continue
            
        if task_description.lower() in ['quit', 'exit', 'q']:
            return None
            
        if len(task_description) < 3:
            print("⚠️  Task description too short. Please be more specific.")
            continue
            
        return task_description

def main():
    """Main CLI entry point for task generation."""
    print("=" * 50)
    print("🎯 AI TASK GENERATOR")
    print("Turn your thoughts into actionable tasks")
    print("=" * 50)

    # Validate setup
    if not validate_setup():
        return 1

    # Get user task description
    task_description = get_user_input()
    if not task_description:
        print("👋 Goodbye!")
        return 0

    try:
        # Get AI response
        print("\n🤖 Processing with AI...")
        ai_response = get_task_from_ai(task_description)

        if not ai_response or ai_response.startswith("Error"):
            print(f"❌ AI processing failed: {ai_response or 'No response received'}")
            print("💡 Check your OpenAI API key and internet connection")
            return 1

        # Parse AI response
        task_data = parse_ai_response(ai_response)

        print(f"\n✅ Generated Task: {task_data['title']}")
        print(f"📌 Priority: {task_data['priority']}")
        print(f"📅 Due: {task_data.get('due_date', 'Today')}")

        # Ask user if they want to proceed with outputs
        print(f"\n📄 Create outputs? (PDF, image, print) [Y/n]: ", end="")
        create_outputs = input().strip().lower()
        
        if create_outputs in ['n', 'no']:
            print("✅ Task created successfully (no outputs generated)")
            return 0

        # Create outputs
        print("\n📄 Creating outputs...")
        outputs_created = []
        
        # Create PDF for viewing
        try:
            pdf_path = create_task_pdf(task_data)
            if pdf_path:
                print(f"   ✅ PDF saved: {pdf_path}")
                outputs_created.append("PDF")
            else:
                print(f"   ⚠️  PDF creation skipped (reportlab not available)")
        except Exception as e:
            print(f"   ❌ PDF creation failed: {e}")

        # Create image for printing
        image_path = None
        try:
            image_path = create_task_html_image(task_data)
            if not image_path:
                # Fallback to PIL method
                image_path = create_task_image(task_data)
            
            if image_path:
                print(f"   ✅ Image saved: {image_path}")
                outputs_created.append("Image")
            else:
                print(f"   ⚠️  Image creation failed (check image dependencies)")
        except Exception as e:
            print(f"   ❌ Image creation failed: {e}")

        # Print if printer is available and image was created
        if image_path:
            print(f"\n🖨️  Print to thermal printer? [y/N]: ", end="")
            should_print = input().strip().lower()
            
            if should_print in ['y', 'yes']:
                try:
                    print("   🖨️  Sending to printer...")
                    print_to_thermal_printer(image_path)
                    print("   ✅ Printed successfully!")
                    outputs_created.append("Print")
                except Exception as e:
                    print(f"   ❌ Printing failed: {e}")
                    print("   💡 Make sure your thermal printer is connected and configured")

        # Summary
        print(f"\n" + "=" * 50)
        if outputs_created:
            print(f"🎉 Task generation complete! Created: {', '.join(outputs_created)}")
        else:
            print("✅ Task generated (no outputs created)")
        print("=" * 50)
        
        return 0

    except KeyboardInterrupt:
        print("\n\n👋 Operation cancelled by user")
        return 0
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Run 'python setup_validation.py' to check your setup")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)