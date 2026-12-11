import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { QueryKey } from "@/core/lib/consts";
import { getSkills, getStepLogs, getUserSkills, logStep, setCurrentStep, startSkill } from "./api";

export const useSkillsQuery = () => useQuery({ queryKey: [QueryKey.SKILLS], queryFn: getSkills });

export const useUserSkillsQuery = () => useQuery({ queryKey: [QueryKey.USER_SKILLS], queryFn: getUserSkills });

export const useStepLogsQuery = (skillId: number) => useQuery({
    queryKey: [QueryKey.STEP_LOGS, skillId],
    queryFn: () => getStepLogs(skillId),
});

export const useStartSkillMutation = () => {
    const qc = useQueryClient();
    return useMutation({
        mutationFn: (p: { skill: number; step: number }) => startSkill(p.skill, p.step),
        onSuccess: () => qc.invalidateQueries({ queryKey: [QueryKey.USER_SKILLS] }),
    });
};

export const useSetStepMutation = () => {
    const qc = useQueryClient();
    return useMutation({
        mutationFn: (p: { id: number; step: number }) => setCurrentStep(p.id, p.step),
        onSuccess: () => qc.invalidateQueries({ queryKey: [QueryKey.USER_SKILLS] }),
    });
};

export const useLogStepMutation = () => {
    const qc = useQueryClient();
    return useMutation({
        mutationFn: (p: { step: number; sets: number; value: number; notes?: string }) =>
            logStep(p.step, p.sets, p.value, p.notes),
        onSuccess: () => {
            qc.invalidateQueries({ queryKey: [QueryKey.USER_SKILLS] });
            qc.invalidateQueries({ queryKey: [QueryKey.STEP_LOGS] });
        },
    });
};
