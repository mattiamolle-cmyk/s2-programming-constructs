risultati <- c()

for (i in 2:5) {  # I changed 4 to 5 because R's `:` operator is inclusive on both ends, so `2:4` was just a wrong upper bound.
  print(paste("this is number", i))
  risultati <- c(risultati, i)
}

stopifnot(length(risultati) == 4, all(risultati == c(2, 3, 4, 5)))
