# xylem:job xylem:math.step_unclamped
# xylem:function step_unclamped_pl

sub step_unclamped_pl {
    my ($edge, $x, $width) = @_;
    if ($width <= 0) {
        return undef;
    }
    return ($x - $edge) / $width + 0.5;
}
