def isAnagram():
    input1 = input("input first string : ")
    input2 = input("input second string : ")
    
    if len(input1) == len(input2):
        
       if input1.isalpha() and input2.isalpha():
           inputval1 = input1.lower().strip()
           inputval2 = input2.lower().strip()
           
           if sorted(inputval1) == sorted(inputval2):
               print("It is Anagram")
          
           else: 
               print("It is not an Anagram")
           
       else :
           print("Please enter input in string only")
    else :
        print("It is not Anagram")
    
isAnagram()