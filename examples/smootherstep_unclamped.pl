# xylem:job xylem:math.smootherstep_unclamped
# xylem:function smootherstep_unclamped_pl

sub smootherstep_unclamped_pl {
    my ($edge0, $edge1, $x) = @_;
    if ($edge0 == $edge1) {
        return undef;
    }
    my $t = ($x - $edge0) / ($edge1 - $edge0);
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
