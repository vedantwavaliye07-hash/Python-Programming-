letter = ''' Dear <|name|>,
            You are selected! 
            <|date|>'''

print(letter.replace("<|name|>", "Vedant").replace("<|date|>", "20/06/2024")) 
