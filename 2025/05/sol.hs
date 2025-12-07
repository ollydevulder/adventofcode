main = do
  contents <- getContents
  let (rawRanges, _ : rawIds) = span (/= "") $ lines contents
      ranges :: [(Int, Int)]
      ranges =
        let splitRange = (\(x, _ : y) -> (read x, read y)) . span (/= '-')
         in map splitRange rawRanges

      ids :: [Int]
      ids = map read rawIds

      simplifiedRanges = foldl (flip addRange) [] ranges

      inRange :: Int -> Bool
      inRange n = any (\(a, b) -> a <= n && n <= b) simplifiedRanges
   in do
        print $ sum $ map ((\x -> if x then 1 else 0) . inRange) ids
        print $ sum $ map (\(a, b) -> b - a + 1) simplifiedRanges

addRange :: (Int, Int) -> [(Int, Int)] -> [(Int, Int)]
addRange r [] = [r]
addRange newRange (r : rs)
  | newUpper < lower = newRange : r : rs
  | newUpper <= upper = (min newLower lower, upper) : rs
  | newUpper > upper =
      if newLower <= upper
        then addRange (min newLower lower, newUpper) rs
        else r : addRange newRange rs
  where
    (newLower, newUpper) = newRange
    (lower, upper) = r
