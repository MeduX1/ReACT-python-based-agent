import ollama #type:ignore

def calculator(a,b,operation):
    if operation == '+':
        result = a+b
    elif operation == '-':
        result = a-b
    elif operation == '*':
        result = a*b
    elif operation == '/':
        if b != 0:
            result = a/b
        else:
            return 'Error cannot divide by 0'
    return result




System_Prompt = """
You are an agentic AI with access to a calculator tool.
You work in a loop of THOUGHT, ACTION, PAUSE, and OBSERVATION.

Strict Rules:
1. You can ONLY use these operators: +, -, *, /
2. After you output an ACTION, you MUST completely stop generating text. Do not write the OBSERVATION yourself.
3. You MUST format your action EXACTLY with pipes like this: ACTION: Calculate | number | operator | number
4. If you have the final answer, output exactly: "FINAL ANSWER: [your answer]

Example Session:
QUESTION: calculate 250*4.
THOUGHT: I need to calculate 250*4.
ACTION: Calculate | 250 | * | 4
PAUSE
"""


def run_agent(user_query):
    messages = [{'role':'system','content':System_Prompt},{'role':'user','content':user_query}]

    print(f"User: {user_query}\n")

    while True:
        response = ollama.chat(model = 'llama3.2:latest', messages =messages )
        ai_text = response['message']['content']

        print(f"\n--- AI OUTPUT ---\n{ai_text}")

        messages.append({'role':'assistant','content':ai_text})


        if 'ACTION' in ai_text:
            print('\n[SYSTEM LOG] Intercepted tool request. Executing Python...')
            
            lines = [line.strip() for line in ai_text.splitlines() if line.startswith('ACTION')]
            Action_command = lines[0]
            parts = Action_command.split('|')

            print('action command is',Action_command)

            print(parts[1])
            print(parts[2])
            print(parts[3])
            operand_1 = float(parts[1].strip())
            operation = parts[2].strip()
            operand_2 = float((parts[3].strip()))
            answer = calculator(operand_1,operand_2,operation)
            observation = f"OBSERVATION: {answer}"
            messages.append({'role':'user','content':observation})
            #messages.append({'role':'assistant','content':'I have the Result'})
            #messages.append({'role':'assistant','content':f'FINAL ANSWER: {answer}'})

        if 'FINAL ANSWER' in ai_text:
            print('"\n*** AGENT FINISHED ***')

            break


if __name__ == '__main__':
    run_agent("I have 47 apples. If I divide them equally among 5 friends, how many apples does each friend get?")










