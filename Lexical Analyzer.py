"""
Simple Finite Automaton - Recognizing the keyword "then"
(Based on the example from Automata Theory slides)
 
State Diagram:
START -> t -> th -> the -> then (ACCEPT)
"""
 
def recognize_then(input_string):
    """
    Finite Automaton to recognize the keyword 'then'
    
    States:
    - q0: START (empty string)
    - q1: Read 't'
    - q2: Read 'th'
    - q3: Read 'the'
    - q4: Read 'then' (ACCEPT STATE)
    """
    
    state = "q0"  # Start state
    position = 0
    
    print(f"\nInput: '{input_string}'")
    print(f"State transitions:")
    print(f"  {state} (START)", end="")
    
    for char in input_string:
        # State transitions based on current state and input character
        if state == "q0" and char == 't':
            state = "q1"
        elif state == "q1" and char == 'h':
            state = "q2"
        elif state == "q2" and char == 'e':
            state = "q3"
        elif state == "q3" and char == 'n':
            state = "q4"
        else:
            # Invalid transition - reject
            print(f" --[{char}]--> REJECT ✗")
            return False
        
        position += 1
        print(f" --[{char}]--> {state}", end="")
    
    # Check if we reached the accept state
    if state == "q4":
        print(f" (ACCEPT ✓)")
        return True
    else:
        print(f" (REJECT ✗ - incomplete)")
        return False
 
 
# Test cases
if __name__ == "__main__":
    print("="*60)
    print("FINITE AUTOMATON: Recognizing keyword 'then'")
    print("="*60)
    
    # Get input from user
    test_string = input("\nEnter a string to test: ")
    
    result = recognize_then(test_string)
    
    print("\n" + "="*60)
    if result:
        print("Result: ACCEPTED ✓")
        print("The string '{}' is the keyword 'then'".format(test_string))
    else:
        print("Result: REJECTED ✗")
        print("The string '{}' is NOT the keyword 'then'".format(test_string))
    print("="*60)