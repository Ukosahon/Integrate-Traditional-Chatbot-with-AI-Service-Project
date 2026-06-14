from botbuilder.core import ActivityHandler, TurnContext

from config import DefaultConfig
from services.sentiment_service import SentimentService

config = DefaultConfig()

sentiment_service = SentimentService(
    config.AZURE_ENDPOINT,
    config.AZURE_KEY
)


class StudentBot(ActivityHandler):

   async def on_message_activity(self, turn_context):

        user_input = turn_context.activity.text.strip()

        if not user_input:
            await turn_context.send_activity(
                "I didn't receive any text."
            )
            return

        lower_input = user_input.lower()

        # HELP
        if lower_input == "help":

            response = """
    I can help with:

    • Courses
    • Assignments
    • Deadlines
    • Faculty Contact
    • Registration
    • Library Support
    • Student Services

    I can also analyze the sentiment of your messages.
    """

            await turn_context.send_activity(response)
            return

        # COURSES
        elif "course" in lower_input:

            await turn_context.send_activity(
                "You can access course information through UCumberlands One."
            )
            return

        # ASSIGNMENTS
        elif "assignment" in lower_input:

            await turn_context.send_activity(
                "Please check Blackboard for assignment details and due dates."
            )
            return

        # LIBRARY
        elif "library" in lower_input:

            await turn_context.send_activity(
                "The university library provides research databases and online resources."
            )
            return

        # SENTIMENT ANALYSIS

        sentiment = sentiment_service.analyze(user_input)

        if sentiment == "positive":

            response = (
                f"😊 Positive Sentiment Detected\n\n"
                f"You said: {user_input}\n\n"
                f"I'm glad to hear that!"
            )

        elif sentiment == "negative":

            response = (
                f"😟 Negative Sentiment Detected\n\n"
                f"You said: {user_input}\n\n"
                f"Sorry to hear that."
            )

        else:

            # detect gibberish

            if len(user_input.split()) == 1 and len(user_input) > 8:

                response = (
                    "I couldn't understand your message.\n\n"
                    "Try asking about:\n"
                    "• Courses\n"
                    "• Assignments\n"
                    "• Registration\n"
                    "• Library Services\n"
                    "• Student Support\n\n"
                    "Type 'help' for more options."
                )

            else:

                response = (
                    f"😐 Neutral Sentiment\n\n"
                    f"You said: {user_input}\n\n"
                    f"Thank you for sharing."
                )

        await turn_context.send_activity(response)

        print("Endpoint:", config.AZURE_ENDPOINT)
        print("Key Exists:", bool(config.AZURE_KEY))

#    async def on_message_activity(self, turn_context: TurnContext):

#     user_input = turn_context.activity.text.lower().strip()

#     if "hello" in user_input or "hi" in user_input or "hey" in user_input:

#         response = (
#             "Hello! I am StudentBot. "
#             "I am a traditional rule-based chatbot designed to assist students. "
#             "Type 'help' to see my capabilities."
#         )

#     elif "help" in user_input:

#         response = """
# I can help with:

# • Courses
# • Assignments
# • Deadlines
# • Faculty Contact
# • Registration
# • Library Support
# • GitHub Submission
# • Traditional Chatbots
# • Student Services
# """

#     elif "course" in user_input:

#         response = (
#             "Available programs include Artificial Intelligence, "
#             "Data Science, Cloud Computing, Cybersecurity, "
#             "and Information Technology."
#         )

#     elif "assignment" in user_input:

#         response = (
#             "For this assignment, students should create a traditional chatbot, "
#             "document the chatbot development lifecycle, submit a ZIP archive, "
#             "and provide a GitHub repository URL."
#         )

#     elif "deadline" in user_input:

#         response = (
#             "Please consult your course portal for official assignment deadlines. "
#             "Early submission is recommended."
#         )

#     elif "registration" in user_input:

#         response = (
#             "Course registration is completed through the student portal. "
#             "Students should verify prerequisites before enrolling."
#         )

#     elif "library" in user_input:

#         response = (
#             "The library provides access to academic journals, research databases, "
#             "APA citation support, and study resources."
#         )

#     elif "faculty" in user_input or "contact" in user_input:

#         response = (
#             "For academic questions, contact your instructor through the course portal. "
#             "For technical issues, contact university IT support."
#         )

#     elif "github" in user_input:

#         response = (
#             "Upload your source code to GitHub and include the repository URL "
#             "in your final report."
#         )

#     elif "traditional chatbot" in user_input:

#         response = (
#             "A traditional chatbot uses predefined rules, keyword matching, "
#             "and pattern recognition instead of a large language model."
#         )

#     elif "service" in user_input:

#         response = (
#             "Student services include academic advising, career services, "
#             "library support, and technical assistance."
#         )

#     else:

#         response = (
#             "Sorry, I do not understand that request. "
#             "Type 'help' for available commands."
#         )

#     await turn_context.send_activity(response)
    