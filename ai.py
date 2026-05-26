import os
from openai import OpenAI
import userinfo

client = OpenAI(api_key =os.geten("OPENAI_API_KEY"))

"""
function to generate custom prompt from user's inputed info
and returns ui ready object
"""
def GeneratePlan(height: float, weight: float, age: int, goal: str, muscles: str, fat_loss: float) -> userinfo.FitnessPlan:
    
    #constructing promt that ai will recieved 
    prompt = f"""
    You are an expert elite personal trainer and nutritionist. Generate a comprehensive fitness and nutrition plan based exactly on these user metrics:
    - Height: {height} cm
    - Weight: {weight} lbs
    - Age: {age} years old
    - Primary Goal: {goal}
    - Prioritized Muscle Groups: {muscles}
    - Target Body Fat Reduction: {fat_loss}%
    
    You must determine the optimal training split layout, individual exercise names, exact sets, specific target rep ranges, daily caloric targets, and daily step tracking targets.
    """

    response = client.beta.chat.completions.parse(
        model = "gpt-4.1",
        messages=[
            {"role": "system", "content": "You are a helpful fitness coaching assistant that only responds in strict structured data formats." },
            {"role": "user","content": prompt}
        ],
        #forces ai to parse responses into UI template
        ResponseFormat=userinfo.FitnessPan,
    )
    StructuredPlan = response.choices[0].message.parsed
    return StructuredPlan