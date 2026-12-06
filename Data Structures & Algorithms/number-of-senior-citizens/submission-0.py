class Solution:
    def countSeniors(self, details: List[str]) -> int:
        ans = 0

        for detail in details:
            age = detail[10+1:10+1+2]

            if int(age) > 60:
                ans += 1

        return ans
        