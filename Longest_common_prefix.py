def longestCommonPrefix(strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if len(strs) == 1:
            return strs[0]
        else:
            
            for wo in strs: # Checks for empty strings
                if len(wo) == 0:
                    return ""

            max_length = 200
            initial_letter = strs[0][0]
            current_prefix = ""
            current_prefix += initial_letter

            for word in strs: # Finds the largest possible prefix
                if len(word) < max_length:
                    max_length = len(word)

            x = 0      

            while x < max_length:
                current_letter = strs[0][x] 
                for word in strs:
                    if word[x] != current_letter and x == 0:
                        return ""
                    elif word[x] != current_letter and x > 0:
                        return current_prefix
            
                if x != 0:
                    current_prefix += word[x]
                x += 1     

            return current_prefix
        
