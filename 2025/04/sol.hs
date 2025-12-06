main = do
  content <- getContents
  print $ length . getAccessibleRolls . lines $ content
  print $ countRemovableRolls . lines $ content

countRemovableRolls :: [String] -> Int
countRemovableRolls grid
  | n == 0 = 0
  | otherwise = n + countRemovableRolls updatedGrid
  where
    accessibleRolls = getAccessibleRolls grid
    n = length accessibleRolls
    cols = length $ head grid
    rows = length grid

    updatedGrid =
      [ [ let oldValue = grid !! y !! x
           in if (x, y) `elem` accessibleRolls then '.' else oldValue
          | x <- [0 .. cols - 1]
        ]
        | y <- [0 .. rows - 1]
      ]

getAccessibleRolls :: [String] -> [(Int, Int)]
getAccessibleRolls grid = filter isAccessible (xs `zip` ys)
  where
    cols = length $ head grid
    rows = length grid
    xs = cycle [0 .. cols - 1]
    ys = foldr1 (++) [replicate cols i | i <- [0 .. rows - 1]]

    isAccessible :: (Int, Int) -> Bool
    isAccessible (x, y)
      | c == '.' = False
      | c == '@' = length (filter (== '@') $ getNbValues (x, y)) < 4
      where
        inBounds :: (Int, Int) -> Bool
        inBounds (a, b) = 0 <= a && a < cols && 0 <= b && b < rows

        getValue :: (Int, Int) -> Char
        getValue (a, b) = grid !! b !! a

        getNbValues :: (Int, Int) -> String
        getNbValues = map getValue . filter inBounds . getNbCoords

        c = getValue (x, y)

getNbCoords :: (Int, Int) -> [(Int, Int)]
getNbCoords (x, y) =
  [ (x + i, y + j) | i <- [-1 .. 1], j <- [-1 .. 1], not (i == j && i == 0)
  ]

