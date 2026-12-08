# xylem:job xylem:physics.circle_circle
# xylem:function circle_circle_pl

sub circle_circle_pl {
    my ($c1x, $c1y, $r1, $c2x, $c2y, $r2) = @_;
    my $dx = $c2x - $c1x;
    my $dy = $c2y - $c1y;
    my $reach = $r1 + $r2;
    return $dx * $dx + $dy * $dy <= $reach * $reach;
}
