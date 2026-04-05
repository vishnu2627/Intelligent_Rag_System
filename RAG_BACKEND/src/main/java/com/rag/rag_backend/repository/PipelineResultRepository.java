package com.rag.rag_backend.repository;

import com.rag.rag_backend.entity.PipelineResult;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.util.List;

public interface PipelineResultRepository extends JpaRepository<PipelineResult, Long> {
    @Query("""
SELECT p.pipelineName,
       AVG(p.score),
       AVG(p.latency),
       COUNT(p)
FROM PipelineResult p
GROUP BY p.pipelineName
ORDER BY AVG(p.score) DESC
""")
    List<Object[]> getLeaderboard();


}
