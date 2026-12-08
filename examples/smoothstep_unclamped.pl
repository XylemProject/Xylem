# xylem:job xylem:math.smoothstep_unclamped
# xylem:function smoothstep_unclamped_pl

sub smoothstep_unclamped_pl {
    my ($edge0, $edge1, $x) = @_;
    if ($edge0 == $edge1) {
        return undef;
    }
    my $t = ($x - $edge0) / ($edge1 - $edge0);
    return $t * $t * (3 - 2 * $t);
}
