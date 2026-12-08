# xylem:job xylem:physics.spring_damp
# xylem:function spring_damp_pl

sub spring_damp_pl {
    my ($current, $target, $velocity, $omega, $dt) = @_;
    my $x = $omega * $dt;
    my $decay = 1.0 / (1.0 + $x + 0.48 * $x * $x + 0.235 * $x * $x * $x);
    my $change = $current - $target;
    my $temp = ($velocity + $omega * $change) * $dt;
    my $new_velocity = ($velocity - $omega * $temp) * $decay;
    my $new_current = $target + ($change + $temp) * $decay;
    return ($new_current, $new_velocity);
}
