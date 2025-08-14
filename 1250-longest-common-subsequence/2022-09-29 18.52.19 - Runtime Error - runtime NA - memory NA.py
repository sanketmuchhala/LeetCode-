class Solution :
    def longestCommonSubsequence ( self , text1 : str , text2 : str ) -> int :
        dic = defaultdict(list)
        m , n = len ( text1 ) , len ( text2 )
            =
        for i in range ( n - 1 , -1 , -1 ) :
            dic [ text2 [ i ] ] . append ( i )
        nums = []
        for c in text1 :
            if c in dic :
                nums.extend ( dic [ c ] )
        ans = [ ]
        for num in nums :
            idx = bisect . bisect_left ( ans , num )
            if idx len ( ans ) :
                ans.append ( num )
            else :
                   ==
                ans [ idx ] = num
        return len ( ans )