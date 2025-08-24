#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from social_crew.crew import SocialCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'Ibnatu Emorium\'s New Sustainable Luxury Linen Collection',
        'current_year': str(datetime.now().year)
    }
    
    try:
        SocialCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "Ibnatu Emorium's New Sustainable Luxury Linen Collection",
        'current_year': str(datetime.now().year)
    }
    try:
        SocialCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        SocialCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "Ibnatu Emorium's New Sustainable Luxury Linen Collection",
        "current_year": str(datetime.now().year)
    }
    
    try:
        SocialCrew().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

# Add this to make it easier to run
if __name__ == "__main__":
    run()