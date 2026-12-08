# xylem:job xylem:math.sine_out
# xylem:function sine_out_pl

sub sine_out_pl {
    my ($t) = @_;
    return sin($t * 3.141592653589793 / 2);
}
