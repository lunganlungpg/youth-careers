package youthcareers

/** One example of every function. */
fun main() {
    println("net jobs: ${jobChange(217.0, 128.0, 1500.0).net}")
    println("job churn: ${jobChange(217.0, 128.0, 1500.0).churn}")
    println("relative gap: ${relativeGap(100.0, 89.1, 100.0, 110.0)}")
    println("wilson low: ${wilson(0.65, 121.0).low}")
    println("wilson high: ${wilson(0.65, 121.0).high}")
    println("difference low: ${difference(0.34, 14384.0, 0.3, 8211.0).low}")
    println("difference high: ${difference(0.34, 14384.0, 0.3, 8211.0).high}")
}
