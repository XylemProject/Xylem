# xylem:job xylem:math.sine_in
# xylem:function sine_in_pl

sub sine_in_pl {
    my ($t) = @_;
    return 1 - cos($t * 3.141592653589793 / 2);
}
