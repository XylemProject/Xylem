# xylem:job xylem:math.smoothstep
# xylem:function smoothstep_pl

sub smoothstep_pl {
    my ($edge0, $edge1, $x) = @_;
    my $t = ($x - $edge0) / ($edge1 - $edge0);
    $t = 0 if $t < 0;
    $t = 1 if $t > 1;
    return $t * $t * (3 - 2 * $t);
}
