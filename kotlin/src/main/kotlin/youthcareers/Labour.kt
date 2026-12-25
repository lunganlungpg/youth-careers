package youthcareers

data class JobChange(val net: Double, val churn: Double)

/** Net change and churn (created plus displaced), as shares of all [employed]. */
fun jobChange(created: Double, displaced: Double, employed: Double): JobChange {
    require(employed > 0)
    return JobChange((created - displaced) / employed, (created + displaced) / employed)
}

/** How far a group is from where it would be had it kept pace with another group. */
fun relativeGap(before: Double, after: Double, otherBefore: Double, otherAfter: Double): Double {
    require(before > 0 && after > 0 && otherBefore > 0 && otherAfter > 0)
    return (after / before) / (otherAfter / otherBefore) - 1
}
