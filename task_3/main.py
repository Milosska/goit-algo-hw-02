def is_symetric(string:str) -> bool:
    open_brackets = ("(", "{", "[")
    close_brackets = (")", "}", "]")
    stack: list[str] = []

    for char in string:
        # Skip non-bracket characters
        if not char in open_brackets and not char in close_brackets:
            continue

        if char in open_brackets:
            stack.append(char)
            continue

        if char in close_brackets:
            # The string cannot be symetric if it starts from the closing bracket
            if len(stack) == 0:
                return False
            
            if open_brackets.index(stack[-1]) == close_brackets.index(char):
                stack.pop()
                continue

            # The string cannot be symetric if current close bracket 
            # do not correspond the last open bracket in the stack
            else:
                return False

    return len(stack) == 0

assert is_symetric("[{( 1 )}]") == True
assert is_symetric("( ){[ 1 ]( 1 + 3 )( ){ }}") == True
assert is_symetric("( 23 ( 2 - 3);:") == False
assert is_symetric("( 11 }:") == False
assert is_symetric("}{( 1 )}]{") == False
assert is_symetric(":") == True # Symetric, as has no bracket that can cause issues