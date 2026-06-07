from botbuilder.core import ActivityHandler, TurnContext


class StudentBot(ActivityHandler):

   async def on_message_activity(self, turn_context: TurnContext):

    user_input = turn_context.activity.text.lower().strip()

    if "hello" in user_input or "hi" in user_input or "hey" in user_input:

        response = (
            "Hello! I am StudentBot. "
            "I am a traditional rule-based chatbot designed to assist students. "
            "Type 'help' to see my capabilities."
        )

    elif "help" in user_input:

        response = """
I can help with:

• Courses
• Assignments
• Deadlines
• Faculty Contact
• Registration
• Library Support
• GitHub Submission
• Traditional Chatbots
• Student Services
"""

    elif "course" in user_input:

        response = (
            "Available programs include Artificial Intelligence, "
            "Data Science, Cloud Computing, Cybersecurity, "
            "and Information Technology."
        )

    elif "assignment" in user_input:

        response = (
            "For this assignment, students should create a traditional chatbot, "
            "document the chatbot development lifecycle, submit a ZIP archive, "
            "and provide a GitHub repository URL."
        )

    elif "deadline" in user_input:

        response = (
            "Please consult your course portal for official assignment deadlines. "
            "Early submission is recommended."
        )

    elif "registration" in user_input:

        response = (
            "Course registration is completed through the student portal. "
            "Students should verify prerequisites before enrolling."
        )

    elif "library" in user_input:

        response = (
            "The library provides access to academic journals, research databases, "
            "APA citation support, and study resources."
        )

    elif "faculty" in user_input or "contact" in user_input:

        response = (
            "For academic questions, contact your instructor through the course portal. "
            "For technical issues, contact university IT support."
        )

    elif "github" in user_input:

        response = (
            "Upload your source code to GitHub and include the repository URL "
            "in your final report."
        )

    elif "traditional chatbot" in user_input:

        response = (
            "A traditional chatbot uses predefined rules, keyword matching, "
            "and pattern recognition instead of a large language model."
        )

    elif "service" in user_input:

        response = (
            "Student services include academic advising, career services, "
            "library support, and technical assistance."
        )

    else:

        response = (
            "Sorry, I do not understand that request. "
            "Type 'help' for available commands."
        )

    await turn_context.send_activity(response)
    