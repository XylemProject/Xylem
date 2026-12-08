# xylem:job xylem:math.step
# xylem:function step_pl

sub step_pl {
    my ($edge, $x) = @_;
    if ($x < $edge) {
        return 0;
    }
    return 1;
}
