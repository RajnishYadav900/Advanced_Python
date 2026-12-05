import stack
def evaluate_postfix(expression):
    stack=stack(20)
    for ch in expression:
        if ch.isdigit():
            
            stack.push(int(ch))
        else:
            b=stack.pop()
            a=stack.pop()
            
            if ch=='+':
                stack.push(a+b)
            elif ch=='-':
                stack.push(a-b)
            elif ch=='*':
                stack.push(a*b)
            elif ch=='/':
                stack.push(a/b)
                
        return stack.pop()
expr=input("enter postfix expression:")
print("Result:",evaluate_postfix(expr))                            