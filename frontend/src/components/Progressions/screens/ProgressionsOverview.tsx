import {
    Button, Card, CardActions, CardContent, Dialog, DialogActions, DialogContent, DialogTitle,
    LinearProgress, List, ListItemButton, ListItemText, Typography,
} from "@mui/material";
import Grid from "@mui/system/Grid";
import { useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { LoadingPlaceholder } from "@/core/ui/LoadingWidget/LoadingWidget";
import { WgerContainerFullWidth } from "@/core/ui/Widgets/Container";
import { Skill, targetLabel } from "../models";
import { useSkillsQuery, useStartSkillMutation, useUserSkillsQuery } from "../queries";

const StartDialog = ({ skill, onClose, onStart }: {
    skill: Skill | null; onClose: () => void; onStart: (skill: Skill, stepId: number) => void;
}) => (
    <Dialog open={skill !== null} onClose={onClose} fullWidth>
        <DialogTitle>Où en es-tu ? {skill ? `– ${skill.name}` : ""}</DialogTitle>
        <DialogContent>
            <Typography variant="body2" sx={{ mb: 1 }}>
                Choisis la première étape que tu ne réussis pas encore avec la cible indiquée.
                Tu pourras toujours changer d'étape ensuite.
            </Typography>
            <List>
                {skill?.steps.map((s) => (
                    <ListItemButton key={s.id} onClick={() => onStart(skill, s.id)}>
                        <ListItemText primary={`${s.order}. ${s.name}`} secondary={`Cible : ${targetLabel(s)}`} />
                    </ListItemButton>
                ))}
            </List>
        </DialogContent>
        <DialogActions><Button onClick={onClose}>Annuler</Button></DialogActions>
    </Dialog>
);

export const ProgressionsOverview = () => {
    const { lang } = useParams();
    const navigate = useNavigate();
    const skillsQ = useSkillsQuery();
    const userQ = useUserSkillsQuery();
    const startM = useStartSkillMutation();
    const [picking, setPicking] = useState<Skill | null>(null);

    if (skillsQ.isLoading || userQ.isLoading) {
        return <LoadingPlaceholder />;
    }
    const mine = new Map((userQ.data ?? []).map((u) => [u.skill, u]));

    const start = (skill: Skill, stepId: number) => {
        startM.mutate({ skill: skill.id, step: stepId }, {
            onSuccess: () => { setPicking(null); navigate(`/${lang}/progressions/${skill.id}`); },
        });
    };

    return <WgerContainerFullWidth title="Progressions">
        <Grid container spacing={2}>
            {(skillsQ.data ?? []).map((skill) => {
                const u = mine.get(skill.id);
                const step = skill.steps.find((s) => s.id === u?.currentStep);
                const pct = u ? (u.completedAt ? 100 : ((step?.order ?? 1) - 1) / skill.steps.length * 100) : 0;
                return <Grid size={{ xs: 12, sm: 6, md: 4 }} key={skill.id}>
                    <Card sx={{ height: "100%" }}>
                        <CardContent>
                            <Typography variant="h6">{skill.name}</Typography>
                            <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>{skill.description}</Typography>
                            {u && step && <>
                                <Typography variant="body2">
                                    {u.completedAt ? "Parcours terminé 🎉" : `Étape ${step.order}/${skill.steps.length} : ${step.name}`}
                                </Typography>
                                <LinearProgress variant="determinate" value={pct} sx={{ mt: 1 }} />
                            </>}
                        </CardContent>
                        <CardActions>
                            {u
                                ? <Button onClick={() => navigate(`/${lang}/progressions/${skill.id}`)}>Continuer</Button>
                                : <Button onClick={() => setPicking(skill)}>Commencer</Button>}
                        </CardActions>
                    </Card>
                </Grid>;
            })}
        </Grid>
        <StartDialog skill={picking} onClose={() => setPicking(null)} onStart={start} />
    </WgerContainerFullWidth>;
};
