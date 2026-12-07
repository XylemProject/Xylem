# xylem:job xylem:math.hypot
# xylem:function hypot_pl

sub hypot_pl {
    my ($side_a, $side_b) = @_;    # not $a/$b: those are Perl's sort variables
    return sqrt($side_a * $side_a + $side_b * $side_b);
}
