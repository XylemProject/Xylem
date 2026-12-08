# xylem:job xylem:physics.point_in_circle
# xylem:function point_in_circle_pl

sub point_in_circle_pl {
    my ($px, $py, $cx, $cy, $cr) = @_;
    my $dx = $px - $cx;
    my $dy = $py - $cy;
    return $dx * $dx + $dy * $dy <= $cr * $cr;
}
