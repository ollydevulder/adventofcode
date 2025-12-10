subsets :: Int -> [a] -> [[a]]
subsets 0 _ = [[]]
subsets _ [] = []
subsets n (x : xs) = map (x :) (subsets (n - 1) xs) ++ subsets n xs

getArea :: (Int, Int) -> (Int, Int) -> Int
getArea (x1, y1) (x2, y2) = (abs (x1 - x2) + 1) * (abs (y1 - y2) + 1)

getMaxArea :: [(Int, Int)] -> Int
getMaxArea tiles = maximum [getArea a b | [a, b] <- subsets 2 tiles]

readTuple :: String -> (Int, Int)
readTuple = read . ("(" ++) . (++ ")")

main = interact $ show . getMaxArea . map readTuple . lines
