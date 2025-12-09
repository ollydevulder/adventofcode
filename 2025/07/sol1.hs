main = do
  contents <- getContents
  let (row : rows) = lines contents
      beams = [r == 'S' | r <- row]
   in print $ countSplits beams rows

countSplits :: [Bool] -> [String] -> Int
countSplits _ [] = 0
countSplits beams (row:rest) = n + countSplits updatedBeams rest
  where splits = zipWith (&&) beams [r == '^' | r <- row]
        n = length $ filter id splits
        continuedBeams = zipWith (&&) beams [r == '.' | r <- row]
        splitBeams = zipWith (||) (False:splits) (tail splits ++ [False])
        updatedBeams = zipWith (||) continuedBeams splitBeams
