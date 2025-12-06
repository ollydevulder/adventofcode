main = interact $ (++ "\n") . show . countAccessibleRolls . lines

countAccessibleRolls :: [String] -> Int
countAccessibleRolls s = sum $ zipWith (curry checkAccessible) xs ys
  where
    cols = length $ head s
    rows = length s
    xs = cycle [0 .. cols - 1]
    ys = foldr1 (++) [replicate cols i | i <- [0..rows-1]]

    checkAccessible :: (Int, Int) -> Int
    checkAccessible (x, y)
      | c == '.' = 0
      | c == '@' = if length (filter (== '@') $ getNbValues (x, y)) < 4 then 1
                   else 0
      where
        inBounds :: (Int, Int) -> Bool
        inBounds (a, b) = 0 <= a && a < cols && 0 <= b && b < rows

        getValue :: (Int, Int) -> Char
        getValue (a, b) = s !! b !! a

        getNbValues :: (Int, Int) -> String
        getNbValues = map getValue . filter inBounds . getNbCoords

        c = getValue (x, y)

getNbCoords :: (Int, Int) -> [(Int, Int)]
getNbCoords (x, y) = [(x + i, y + j) | i <- [-1..1],
                                       j <- [-1..1],
                                       not (i == j && i == 0)]
