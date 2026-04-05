package com.rag.rag_backend.controller;




import com.rag.rag_backend.dto.ExperimentRequest;
import com.rag.rag_backend.entity.Experiment;
import com.rag.rag_backend.repository.PipelineResultRepository;
import com.rag.rag_backend.service.ExperimentService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/experiments")
@RequiredArgsConstructor
@CrossOrigin
public class ExperimentController {

    private final ExperimentService experimentService;
    private final PipelineResultRepository pipelineResultRepository;

    @PostMapping
    public Experiment saveExperiment(@RequestBody ExperimentRequest request) {

        return experimentService.saveExperiment(request);
    }
    @GetMapping
    public List<Experiment> getExperiments() {
        return experimentService.getAllExperiments();
    }
    @GetMapping("/leaderboard")
    public List<Object[]> getLeaderboard() {
        return experimentService.getLeaderboard();
    }

}