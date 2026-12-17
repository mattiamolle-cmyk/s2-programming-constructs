mean_positive <- function(values) {
  positives <- values[!is.na(values) & values > 0]
  stopifnot(length(positives) > 0)
  mean(positives)
}

print(mean_positive(c(1, -2, 3, 4)))
print(mean_positive(c(1, NA, 3)))
print(mean_positive(c(-1, -2, -3)))
