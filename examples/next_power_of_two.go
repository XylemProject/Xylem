// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_go

package examples

func next_power_of_two_go(n int) int {
	p := 1
	for p < n {
		p *= 2
	}
	return p
}
