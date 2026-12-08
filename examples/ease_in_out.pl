# xylem:job xylem:math.ease_in_out
# xylem:function ease_in_out_pl

sub ease_in_out_pl {
    my ($t) = @_;
    return $t < 0.5 ? 2 * $t * $t : -1 + (4 - 2 * $t) * $t;
}
