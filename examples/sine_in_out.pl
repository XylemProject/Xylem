# xylem:job xylem:math.sine_in_out
# xylem:function sine_in_out_pl

sub sine_in_out_pl {
    my ($t) = @_;
    return 0.5 * (1 - cos(3.141592653589793 * $t));
}
