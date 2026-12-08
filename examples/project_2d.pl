# xylem:job xylem:math.project_2d
# xylem:function project_2d_pl

sub project_2d_pl {
    my ($vx, $vy, $ox, $oy) = @_;
    my $denom = $ox * $ox + $oy * $oy;
    return (0.0, 0.0) if $denom == 0;
    my $scale = ($vx * $ox + $vy * $oy) / $denom;
    return ($scale * $ox, $scale * $oy);
}
