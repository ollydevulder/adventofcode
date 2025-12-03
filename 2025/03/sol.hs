main = do
  contents <- getContents
  print $ solve 2 contents
  print $ solve 12 contents

solve n = sum . map (read . maxNDigitNum n) . lines

maxNDigitNum :: Int -> String -> String
maxNDigitNum n s
 | n == 0 = ""
 | n == l = s
 | otherwise = let window = take (l - n + 1) s;
                   m = maximum window;
               in m:maxNDigitNum (n - 1) (tail $ dropWhile (/= m) s)
 where l = length s

