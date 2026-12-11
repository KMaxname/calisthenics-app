import {
    Alert, Box, Button, Card, CardContent, Chip, Stack, Step, StepContent, StepLabel, Stepper,
    TextField, Typography,
} from "@mui/material";
import { useState } from "react";
import { useParams } from "react-router-dom";
import { LoadingPlaceholder } from "@/core/ui/LoadingWidget/LoadingWidget";
import { WgerContainerFullWidth } from "@/core/ui/Widgets/Container";
import { targetLabel, unitLabel } from "../models";
import {
    useLogStepMutation, useSetStepMutation, useSkillsQuery, useStepLogsQuery, useUserSkillsQuery,
} from "../queries";

export const SkillDetail = () => {
    const skillId = Number(useParams().skillId);
    const skillsQ = useSkillsQuery();
    const userQ = useUserSkillsQuery();
    const logsQ = useStepLogsQuery(skillId);
    const logM = useLogStepMutation();
    const setM = useSetStepMutation();
    const [sets, setSets] = useState("3");
    const [value, setValue] = useState("");
    const [msg, setMsg] = useState<{ sev: "success" | "info" | "warning"; text: string } | null>(null);

    if (skillsQ.isLoading || userQ.isLoading) {
        return <LoadingPlaceholder />;
    }
    const skill = skillsQ.data?.find((s) => s.id === skillId);
    const us = userQ.data?.find((u) => u.skill === skillId);
    if (!skill || !us) {
        return <WgerContainerFullWidth title="Progression">
            <Typography>Parcours introuvable : commence-le depuis la page Progrès.</Typography>
        </WgerContainerFullWidth>;
    }
    const current = skill.steps.find((s) => s.id === us.currentStep) ?? skill.steps[0];
    const lastLogs = (logsQ.data ?? []).filter((l) => l.step === current.id).slice(0, 5);

    const submit = () => {
        const v = Number(value), n = Number(sets);
        if (!v || !n) { return; }
        logM.mutate({ step: current.id, sets: n, value: v }, {
            onSuccess: (r) => {
                setValue("");
                if (r.completed) { setMsg({ sev: "success", text: "Parcours terminé, bravo ! 🎉" }); }
                else if (r.advanced) { setMsg({ sev: "success", text: "Étape validée ! L'étape suivante est débloquée." }); }
                else if (r.validated) { setMsg({ sev: "success", text: "Cible atteinte. Encore une séance comme ça pour valider l'étape." }); }
                else { setMsg({ sev: "info", text: "Enregistré. La cible n'est pas encore atteinte, continue." }); }
            },
            onError: () => setMsg({ sev: "warning", text: "Échec de l'enregistrement." }),
        });
    };

    return <WgerContainerFullWidth title={skill.name}>
        <Stack spacing={2}>
            <Card>
                <CardContent>
                    <Typography variant="overline">Étape en cours</Typography>
                    <Typography variant="h6">{current.order}. {current.name}</Typography>
                    <Typography variant="body2" color="text.secondary">{current.description}</Typography>
                    <Box sx={{ my: 1 }}>
                        <Chip size="small" label={`Cible : ${targetLabel(current)}`} sx={{ mr: 1 }} />
                        {current.equipment && <Chip size="small" variant="outlined" label={current.equipment} />}
                    </Box>
                    <Typography variant="body2">
                        Validation : {us.streak}/{us.advanceAfter} séances de suite à la cible.
                    </Typography>
                    <Stack direction="row" spacing={1} sx={{ mt: 2 }}>
                        <TextField label="Séries" type="number" size="small" value={sets}
                            onChange={(e) => setSets(e.target.value)} sx={{ width: 90 }} />
                        <TextField label={`Meilleure série (${unitLabel(current.metric)})`} type="number" size="small"
                            value={value} onChange={(e) => setValue(e.target.value)} sx={{ flex: 1 }} />
                        <Button variant="contained" onClick={submit} disabled={logM.isPending}>Enregistrer</Button>
                    </Stack>
                    {msg && <Alert severity={msg.sev} sx={{ mt: 2 }}>{msg.text}</Alert>}
                    {lastLogs.length > 0 && <Typography variant="caption" component="div" sx={{ mt: 1 }}>
                        Dernières séances : {lastLogs.map((l) => `${l.date} – ${l.sets}×${l.value}${l.validated ? " ✓" : ""}`).join(" · ")}
                    </Typography>}
                </CardContent>
            </Card>

            <Stepper activeStep={current.order - 1} orientation="vertical">
                {skill.steps.map((s) => (
                    <Step key={s.id} completed={s.order < current.order || !!us.completedAt}>
                        <StepLabel>{s.name} <Typography component="span" variant="caption">({targetLabel(s)})</Typography></StepLabel>
                        <StepContent>
                            <Typography variant="body2">{s.description}</Typography>
                        </StepContent>
                    </Step>
                ))}
            </Stepper>

            <Typography variant="subtitle2">Ajuster ton niveau</Typography>
            <Stack direction="row" spacing={1}>
                <Button size="small" disabled={current.order <= 1 || setM.isPending}
                    onClick={() => setM.mutate({ id: us.id, step: skill.steps[current.order - 2].id })}>
                    Redescendre d'une étape
                </Button>
                <Button size="small" disabled={current.order >= skill.steps.length || setM.isPending}
                    onClick={() => setM.mutate({ id: us.id, step: skill.steps[current.order].id })}>
                    Passer à l'étape suivante
                </Button>
            </Stack>
        </Stack>
    </WgerContainerFullWidth>;
};
